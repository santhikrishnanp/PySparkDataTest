def compare_schemas(df1, expected_schema):
    actual = [(f.name, f.dataType.simpleString()) for f in df1.schema.fields]
    expected = [(col["name"], col["type"]) for col in expected_schema]
    return actual == expected

def validate_schema(df, expected_schema):
    actual = [(f.name, f.dataType.simpleString()) for f in df.schema.fields]
    expected = [(col["name"], col["type"]) for col in expected_schema]

    return actual == expected

