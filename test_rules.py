from app.analysis.rule_engine import evaluate

features = [

    {

        "feature_type": "DATABASE_QUERY"

    },

    {

        "feature_type": "USER_INPUT"

    }

]

results = evaluate(features)

for finding in results:

    print(finding)