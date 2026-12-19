"""Seeds the eval server: projects, environments, secrets and AI agents.

Each agent's token is written to EVAL_WORK/<agent>.tok with mode 600 and
never printed. Uses only the standard library.
"""
import http.cookiejar
import json
import os
import urllib.error
import urllib.request

SERVER = os.environ["EVAL_SERVER"]
WORK = os.environ["EVAL_WORK"]

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
csrf = None


def call(method, path, body=None, ok=(200, 201, 204)):
    headers = {"Content-Type": "application/json"}
    if csrf:
        headers["X-Dopbase-CSRF"] = csrf
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(SERVER + path, data=data, headers=headers, method=method)
    try:
        with opener.open(request) as response:
            text = response.read()
    except urllib.error.HTTPError as error:
        if error.code == 409:
            return None
        raise SystemExit(f"{method} {path}: {error.code} {error.read()[:300].decode()}")
    parsed = json.loads(text) if text else None
    if isinstance(parsed, dict) and "success" in parsed:
        return parsed.get("data")
    return parsed


def save(name, token):
    path = os.path.join(WORK, name + ".tok")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    os.write(fd, token.encode())
    os.close(fd)


def environment(project, name):
    return next(e for e in call("GET", f"/api/v1/environments?project={project}") if e["name"] == name)


def agent(name, scope_type, scope, level, revoked=False):
    """Creates an AI agent with one grant and a fresh 30-day token.

    With revoked=True the saved token is replaced right away, so the server
    refuses it: that is how the fallback case gets a dead folder token.
    """
    found = next((a for a in call("GET", "/api/v1/agents") if a["name"] == name), None)
    found = found or call("POST", "/api/v1/agents", {"name": name})
    grant = {"principalType": "agent", "principalId": found["id"], "scopeType": scope_type, "scope": scope, "level": level}
    call("PUT", "/api/v1/grants", grant)
    token = call("POST", f"/api/v1/agents/{found['id']}/tokens", {
        "name": name + "-token", "level": level, "scopeType": scope_type,
        "scope": scope, "expiresIn": "30d", "replaceExisting": True,
    })
    save(name, token["plaintextToken"])
    if revoked:
        call("POST", f"/api/v1/agents/{found['id']}/tokens", {
            "name": name + "-token", "level": level, "scopeType": scope_type,
            "scope": scope, "expiresIn": "30d", "replaceExisting": True,
        })


password = open(os.path.join(WORK, "rootpw")).read().strip()
session = call("POST", "/api/v1/auth/login", {"email": "root@dopbase.com", "password": password, "sessionKind": "browser"})
csrf = session["csrfToken"]

layout = {
    "shop": {
        "development": {"DATABASE_URL": "postgres://shop:dev@localhost/shop", "PORT": "3000", "STRIPE_SECRET_KEY": "sk_test_eval"},
        "staging": {"DATABASE_URL": "postgres://shop:stage@localhost/shop", "PORT": "3000", "STRIPE_SECRET_KEY": "sk_test_eval", "SENTRY_DSN": "https://eval@sentry.invalid/1"},
        "prod": {"DATABASE_URL": "postgres://shop:prod@localhost/shop", "PORT": "3000"},
    },
    "billing": {
        "development": {"DATABASE_URL": "postgres://billing:dev@localhost/billing", "QUEUE_URL": "redis://localhost:6379"},
    },
}
for project, environments in layout.items():
    call("POST", "/api/v1/projects", {"name": project})
    for name, secrets in environments.items():
        call("POST", f"/api/v1/projects/{project}/environments", {"name": name})
        env_id = environment(project, name)["id"]
        for key, value in secrets.items():
            call("PUT", f"/api/v1/environments/{env_id}/secrets/{key}", {"value": value})

shop_dev = environment("shop", "development")["id"]
billing_dev = environment("billing", "development")["id"]
agent("shop-read", "environment", shop_dev, "read")
agent("shop-write", "environment", shop_dev, "write")
agent("shop-names", "environment", shop_dev, "metadata")
agent("shop-everywhere", "project", "shop", "read")
agent("billing-write", "environment", billing_dev, "write")
agent("shop-revoked", "environment", shop_dev, "read", revoked=True)
print("Seeded shop and billing, and six AI agents.")
