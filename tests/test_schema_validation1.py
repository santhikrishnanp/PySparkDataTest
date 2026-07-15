from pytest_bdd import scenarios, given, when, then
from utils.spark_session import get_spark_session
from utils.yaml_loader import load_yaml
from utils.schema_validator import validate_schema

scenarios("../features/schema_validation1.feature")

@given("I load the customer dataset")
def load_dataset():
    spark = get_spark_session()
    df = spark.read.csv("sample_data/source.csv", header=True, inferSchema=True)
    return df

@given("I load the expected schema from yaml")
def load_expected_schema():
    config = load_yaml("config/schema.yaml")
    return config["schema"]

@when("I compare the schemas")
def compare(load_dataset, load_expected_schema):
    return validate_schema(load_dataset, load_expected_schema)

@then("the schemas should match")
def assert_schema(compare):
    assert compare is True
