import pytest

from fenn.parser import Parser


@pytest.fixture(autouse=True)
def _reset_parser_singleton():
    Parser.reset()
    yield
    Parser.reset()


def test_load_configuration_raises_on_empty_file(tmp_path):
    config_file = tmp_path / "fenn.yaml"
    config_file.write_text("", encoding="utf-8")

    parser = Parser(config_file=config_file)

    with pytest.raises(TypeError, match=str(config_file)):
        parser.load_configuration()


def test_load_configuration_raises_on_non_mapping_top_level(tmp_path):
    config_file = tmp_path / "fenn.yaml"
    config_file.write_text("- just\n- a\n- list\n", encoding="utf-8")

    parser = Parser(config_file=config_file)

    with pytest.raises(TypeError, match=str(config_file)):
        parser.load_configuration()


def test_load_configuration_succeeds_on_valid_mapping(tmp_path):
    config_file = tmp_path / "fenn.yaml"
    config_file.write_text("session_id: test-session\n", encoding="utf-8")

    parser = Parser(config_file=config_file)
    args = parser.load_configuration()

    assert args["session_id"] == "test-session"
    assert args["project"] == config_file.stem
