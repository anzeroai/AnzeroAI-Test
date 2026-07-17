RULES = [

    {
        "name": "Potential SQL Injection",

        "requires": [
            "DATABASE_QUERY",
            "USER_INPUT"
        ],

        "severity": "HIGH"
    },

    {
        "name": "Weak JWT Authentication",

        "requires": [
            "JWT_AUTH",
            "HARDCODED_SECRET"
        ],

        "severity": "HIGH"
    },

    {
        "name": "Potential Command Injection",

        "requires": [
            "COMMAND_EXECUTION",
            "USER_INPUT"
        ],

        "severity": "CRITICAL"
    },

    {
        "name": "Weak Password Storage",

        "requires": [
            "PASSWORD_HASHING"
        ],

        "severity": "LOW"
    }

]


def evaluate(features):

    findings = []

    feature_set = {

        feature["feature_type"]

        for feature in features

    }

    for rule in RULES:

        if all(

            requirement in feature_set

            for requirement in rule["requires"]

        ):

            findings.append({

                "rule": rule["name"],

                "severity": rule["severity"]

            })

    return findings