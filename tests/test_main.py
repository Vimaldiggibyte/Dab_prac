
from dab_project.main import build_table_name


def test_build_table_name():
    result = build_table_name(
        "dab_prac_cat",
        "dab_schema",
        "employees"
    )

    assert result == "dab_prac_cat.dab_schema.employees"


def test_different_table():
    result = build_table_name(
        "dab_prac_cat",
        "dab_schema",
        "transactions"
    )

    assert result == "dab_prac_cat.dab_schema.transactions"
