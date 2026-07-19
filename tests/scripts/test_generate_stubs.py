"""Tests for the generate_stubs.py script."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

# Add the project root directory to the Python path to resolve the 'scripts' module.
# This is necessary because the test file is in a subdirectory 'tests/scripts',
# which can cause import conflicts with the top-level 'scripts' directory.
project_root = Path(__file__).resolve().parents[2]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from scripts import (  # noqa: E402  # Import after sys.path update to avoid shadowing 'scripts' with 'tests/scripts'.
    generate_stubs,
)
from scripts.generate_stubs import (  # noqa: E402  # Import after sys.path update to avoid shadowing 'scripts' with 'tests/scripts'.
    FunctionSpec,
    build_stub_content,
    extract_swig_ignored_functions,
    find_swig_file,
    main,
    normalize_cpp_type,
    normalize_identifier,
    parse_function_member,
    render_function_signature,
    resolve_python_type,
    should_include_function,
)


@pytest.mark.parametrize(
    ("raw_cpp_type", "expected"),
    [
        ("const char *", "const char *"),
        ("  obs_source_t   * ", "obs_source_t *"),
        ("void\xa0*", "void *"),
        ("int &", "int &"),
        ("const std::string &", "const std::string &"),
        ("char * *", "char * *"),
    ],
)
def test_normalize_cpp_type(raw_cpp_type: str, expected: str) -> None:
    """Test that C++ type strings are correctly normalized."""
    assert normalize_cpp_type(raw_cpp_type) == expected


@pytest.mark.parametrize(
    ("raw_name", "index", "expected"),
    [
        ("name", 1, "name"),
        ("class", 1, "class_"),
        ("123_id", 1, "arg_123_id"),
        ("", 2, "arg2"),
        ("a-b", 1, "a_b"),
        ("valid", 1, "valid"),
    ],
)
def test_normalize_identifier(raw_name: str, index: int, expected: str) -> None:
    """Test that parameter names are converted to valid Python identifiers."""
    assert normalize_identifier(raw_name, index) == expected


def test_normalize_identifier_uniqueness() -> None:
    """Test that normalize_identifier ensures unique names within a scope."""
    seen: set[str] = set()
    assert normalize_identifier("param", 1, seen) == "param"
    assert "param" in seen
    assert normalize_identifier("param", 2, seen) == "param1"
    assert "param1" in seen
    assert normalize_identifier("param", 3, seen) == "param2"
    assert "param2" in seen


@pytest.mark.parametrize(
    ("cpp_type", "is_return", "expected_py_type"),
    [
        ("bool", True, "bool"),
        ("const char *", False, "str"),
        ("void", True, "None"),
        ("void", False, "Any"),
        ("obs_source_t *", False, "obs_source_t"),
        ("const obs_data_t *", True, "obs_data_t"),
        ("unknown_type", False, "Any"),
        ("void *", False, "Any"),
        ("int &", False, "int"),
        ("double", True, "float"),
        ("struct some_struct *", False, "Any"),
    ],
)
def test_resolve_python_type(
    cpp_type: str, is_return: bool, expected_py_type: str
) -> None:
    """Test the core C++ to Python type resolution logic."""
    generated_newtypes: set[str] = set()
    py_type = resolve_python_type(
        cpp_type,
        function_name="test_func",
        is_return_type=is_return,
        generated_newtypes=generated_newtypes,
    )
    assert py_type == expected_py_type
    if "obs_source_t" in cpp_type:
        assert "obs_source_t" in generated_newtypes
    if "obs_data_t" in cpp_type:
        assert "obs_data_t" in generated_newtypes


def test_resolve_python_type_manual_override(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that MANUAL_OVERRIDES can override return types."""
    monkeypatch.setitem(generate_stubs.MANUAL_OVERRIDES, "my_func", "OverriddenType")
    generated_newtypes: set[str] = set()
    py_type = resolve_python_type(
        "int",
        function_name="my_func",
        is_return_type=True,
        generated_newtypes=generated_newtypes,
    )
    assert py_type == "OverriddenType"


EMPTY_STR_SET: set[str] = set()


@pytest.mark.parametrize(
    ("func_name", "ignored_set", "expected"),
    [
        ("obs_do_something", {"ignored_func"}, True),
        ("ignored_func", {"ignored_func"}, False),
        ("~MyClass", EMPTY_STR_SET, False),
        ("operator+", EMPTY_STR_SET, False),
        ("_internal_func", EMPTY_STR_SET, False),
    ],
)
def test_should_include_function(
    func_name: str, ignored_set: set[str], expected: bool
) -> None:
    """Test the logic for including/excluding functions from the stub."""
    assert should_include_function(func_name, ignored_set) == expected


def test_parse_function_member() -> None:
    """Test parsing a function's metadata from a Doxygen XML element."""
    xml_string = """
    <memberdef kind="function">
        <type>void</type>
        <name>obs_source_output_video</name>
        <param>
            <type>obs_source_t *</type>
            <declname>source</declname>
        </param>
        <param>
            <type>const struct obs_video_info *</type>
            <declname>ovi</declname>
        </param>
        <briefdescription>
            <para>Outputs a video frame from a source.</para>
        </briefdescription>
    </memberdef>
    """
    member = ET.fromstring(xml_string)
    spec = parse_function_member(member, swig_ignored_functions=set())
    assert spec is not None
    assert spec.name == "obs_source_output_video"
    assert spec.return_type_cpp == "void"
    assert spec.parameters == [
        ("obs_source_t *", "source"),
        ("const struct obs_video_info *", "ovi"),
    ]
    assert spec.brief_description == "Outputs a video frame from a source."


def test_parse_function_member_ignored() -> None:
    """Test that ignored functions are not parsed."""
    xml_string = '<memberdef kind="function"><name>ignored_func</name></memberdef>'
    member = ET.fromstring(xml_string)
    spec = parse_function_member(member, swig_ignored_functions={"ignored_func"})
    assert spec is None


def test_render_function_signature() -> None:
    """Test rendering a standard function signature."""
    spec = FunctionSpec(
        name="my_func",
        return_type_cpp="int",
        parameters=[("const char *", "message"), ("bool", "flag")],
        brief_description="A test function.",
    )
    generated_newtypes: set[str] = set()
    rendered = render_function_signature(spec, generated_newtypes)
    expected = (
        "def my_func(message: str, flag: bool) -> int:\n"
        '    """A test function."""\n'
        "    ...\n"
    )
    assert rendered == expected


def test_render_function_signature_with_any() -> None:
    """Test that 'Any' types trigger a noqa comment."""
    spec = FunctionSpec(
        name="func_with_any",
        return_type_cpp="void *",
        parameters=[("unknown_type *", "data")],
        brief_description="Uses Any.",
    )
    generated_newtypes: set[str] = set()
    rendered = render_function_signature(spec, generated_newtypes)
    expected = (
        "def func_with_any(data: Any) -> Any:  # noqa: ANN401\n"
        '    """Uses Any."""\n'
        "    ...\n"
    )
    assert rendered == expected


def test_build_stub_content() -> None:
    """Test the complete stub file content generation."""
    specs = [
        FunctionSpec(
            name="obs_data_create",
            return_type_cpp="obs_data_t *",
            parameters=[],
            brief_description="Create data.",
        ),
        FunctionSpec(
            name="obs_data_release",
            return_type_cpp="void",
            parameters=[("obs_data_t *", "data")],
            brief_description="Release data.",
        ),
        FunctionSpec(
            name="obs_another_create",
            return_type_cpp="obs_another_t *",
            parameters=[],
            brief_description="Create another.",
        ),
    ]
    content = build_stub_content(specs, enum_specs=[])
    assert "from typing import Any, NewType" in content
    # Check that NewTypes are sorted alphabetically
    assert content.find("obs_another_t") < content.find("obs_data_t")
    assert 'obs_data_t = NewType("obs_data_t", object)' in content
    assert "def obs_data_create() -> obs_data_t:" in content
    assert "def obs_data_release(data: obs_data_t) -> None:" in content


def test_find_swig_file(tmp_path: Path) -> None:
    """Test locating the SWIG file via override and search paths."""
    # Test with override
    swig_file = tmp_path / "obspython.i"
    swig_file.touch()
    assert find_swig_file(swig_file_override=swig_file) == swig_file

    # Test with search path
    search_dir = tmp_path / "search"
    search_dir.mkdir()
    swig_in_search = search_dir / "obspython.i"
    swig_in_search.touch()
    assert find_swig_file(search_paths=[search_dir]) == swig_in_search

    # Test not found
    assert find_swig_file(swig_file_override=Path("nonexistent")) is None
    assert find_swig_file(search_paths=[tmp_path / "nonexistent_dir"]) is None


def test_extract_swig_ignored_functions(tmp_path: Path) -> None:
    """Test extracting ignored function names from a SWIG file."""
    swig_content = """
    %ignore func1;
    %ignore func2(int x);
    // %ignore commented_func;
    %ignore func3;
    """
    swig_file = tmp_path / "test.i"
    swig_file.write_text(swig_content)
    ignored = extract_swig_ignored_functions(swig_file)
    assert ignored == {"func1", "func2", "func3"}


def test_main_integration(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the main script execution end-to-end."""
    # Setup mock XML directory
    xml_dir = tmp_path / "xml"
    xml_dir.mkdir()
    xml_content = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
    <doxygen>
        <compounddef kind="file">
            <sectiondef kind="func">
                <memberdef kind="function">
                    <type>int</type>
                    <name>my_test_func</name>
                    <param><type>const char *</type><declname>p1</declname></param>
                    <briefdescription><para>My func.</para></briefdescription>
                </memberdef>
                <memberdef kind="function">
                    <type>void</type>
                    <name>ignored_func</name>
                    <briefdescription><para>Ignored.</para></briefdescription>
                </memberdef>
            </sectiondef>
        </compounddef>
    </doxygen>
    """
    (xml_dir / "test.xml").write_text(xml_content, encoding="utf-8")

    # Setup mock SWIG file
    swig_file = tmp_path / "obspython.i"
    swig_file.write_text("%ignore ignored_func;")

    # Setup mock output path
    output_file = tmp_path / "obspython.pyi"
    monkeypatch.setattr(generate_stubs, "OUTPUT_STUB_PATH", output_file)

    # Mock sys.argv
    monkeypatch.setattr(
        "sys.argv",
        ["generate_stubs.py", str(xml_dir), "--swig-file", str(swig_file)],
    )

    # Run main
    return_code = main()

    # Assertions
    assert return_code == 0
    assert output_file.exists()
    content = output_file.read_text(encoding="utf-8")
    assert "def my_test_func(p1: str) -> int:" in content
    assert '"""My func."""' in content
    assert "ignored_func" not in content


def test_main_no_swig_file_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that the script exits with an error if the SWIG file is not found."""
    xml_dir = tmp_path / "xml"
    xml_dir.mkdir()
    monkeypatch.setattr(
        "sys.argv",
        ["generate_stubs.py", str(xml_dir)],
    )
    return_code = main()
    assert return_code == 1
    captured = capsys.readouterr()
    assert "Error: SWIG file not found" in captured.err


def test_main_no_xml_dir_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that the script exits with an error if the XML directory is not found."""
    monkeypatch.setattr(
        "sys.argv",
        ["generate_stubs.py", "non_existent_dir"],
    )
    return_code = main()
    assert return_code == 1
    captured = capsys.readouterr()
    assert "Doxygen XML directory does not exist" in captured.err
