"""Regression tests for Hermes skill preload CLI argument normalization."""


def test_parse_skills_argument_splits_comma_separated_values():
    import cli

    assert cli._parse_skills_argument("kanban-worker,hermes-agent,tac-plan") == [
        "kanban-worker",
        "hermes-agent",
        "tac-plan",
    ]


def test_parse_skills_argument_supports_repeated_flags_and_commas():
    import cli

    assert cli._parse_skills_argument(
        ["kanban-worker, hermes-agent", "tac-plan", "hermes-agent"]
    ) == [
        "kanban-worker",
        "hermes-agent",
        "tac-plan",
    ]


def test_top_level_parser_accepts_comma_and_repeated_skill_flags():
    from hermes_cli._parser import build_top_level_parser

    parser, _subparsers, _chat_parser = build_top_level_parser()
    args = parser.parse_args(
        [
            "--skills",
            "kanban-worker,hermes-agent",
            "chat",
            "--skills",
            "tac-plan",
            "-q",
            "noop",
        ]
    )

    assert args.skills == ["kanban-worker,hermes-agent", "tac-plan"]
