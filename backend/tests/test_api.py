def login_as(client, identifier: str, password: str) -> str:
    res = client.post("/api/auth/login", json={"identifier": identifier, "password": password})
    assert res.status_code == 200
    return res.json()["access_token"]


def test_login_success_username_and_email(client):
    res1 = client.post("/api/auth/login", json={"identifier": "admin", "password": "Admin123*"})
    assert res1.status_code == 200
    data1 = res1.json()
    assert "access_token" in data1
    assert data1["user"]["username"] == "admin"
    assert len(data1["menus"]) == 4

    res2 = client.post("/api/auth/login", json={"identifier": "diego@lockton.local", "password": "Diego123*"})
    assert res2.status_code == 200
    data2 = res2.json()
    assert data2["user"]["username"] == "diego"
    assert len(data2["menus"]) == 2


def test_login_wrong_password(client):
    res = client.post("/api/auth/login", json={"identifier": "admin", "password": "WrongPassword"})
    assert res.status_code == 401


def test_unauthenticated_access_rejected(client):
    assert client.get("/api/users").status_code == 401
    assert client.get("/api/menus").status_code == 401
    assert client.get("/api/audit").status_code == 401


def test_standard_user_cannot_access_admin_endpoints(client):
    token = login_as(client, "diego", "Diego123*")
    headers = {"Authorization": f"Bearer {token}"}

    assert client.get("/api/users", headers=headers).status_code == 403
    assert client.post(
        "/api/users",
        headers=headers,
        json={
            "full_name": "Hacker",
            "username": "hacker",
            "email": "hacker@lockton.local",
            "password": "Password123",
            "role_name": "ADMIN",
        },
    ).status_code == 403
    assert client.get("/api/audit", headers=headers).status_code == 403


def test_admin_create_user_and_reject_duplicates(client):
    token = login_as(client, "admin", "Admin123*")
    headers = {"Authorization": f"Bearer {token}"}

    payload = {
        "full_name": "Nuevo Usuario",
        "username": "nuevo1",
        "email": "nuevo1@lockton.com",
        "password": "Password123*",
        "role_name": "USER",
        "is_active": True,
    }
    res = client.post("/api/users", headers=headers, json=payload)
    assert res.status_code == 201
    assert res.json()["username"] == "nuevo1"
    assert "password_hash" not in res.json()

    # Duplicate username
    dup_user = dict(payload, email="otro@lockton.com")
    assert client.post("/api/users", headers=headers, json=dup_user).status_code == 409

    # Duplicate email
    dup_email = dict(payload, username="nuevo2")
    assert client.post("/api/users", headers=headers, json=dup_email).status_code == 409


def test_inactive_user_rejected_on_login(client):
    token = login_as(client, "admin", "Admin123*")
    headers = {"Authorization": f"Bearer {token}"}

    users = client.get("/api/users", headers=headers).json()
    diego = next(u for u in users if u["username"] == "diego")

    patch_res = client.patch(f"/api/users/{diego['id']}/status", headers=headers, json={"is_active": False})
    assert patch_res.status_code == 200
    assert patch_res.json()["is_active"] is False

    login_res = client.post("/api/auth/login", json={"identifier": "diego", "password": "Diego123*"})
    assert login_res.status_code == 403


def test_assign_and_remove_menus_and_prevent_duplicates(client):
    token = login_as(client, "admin", "Admin123*")
    headers = {"Authorization": f"Bearer {token}"}

    users = client.get("/api/users", headers=headers).json()
    usuario2 = next(u for u in users if u["username"] == "usuario2")
    menus = client.get("/api/menus", headers=headers).json()

    # Assign menus including duplicate IDs -> deduplicated cleanly
    menu_ids = [menus[0]["id"], menus[1]["id"], menus[0]["id"]]
    assign_res = client.put(f"/api/users/{usuario2['id']}/menus", headers=headers, json={"menu_ids": menu_ids})
    assert assign_res.status_code == 200
    assert len(assign_res.json()) == 2

    # Remove one menu
    del_res = client.delete(f"/api/users/{usuario2['id']}/menus/{menus[1]['id']}", headers=headers)
    assert del_res.status_code == 204

    remaining = client.get(f"/api/users/{usuario2['id']}/menus", headers=headers).json()
    assert len(remaining) == 1


def test_validation_error_returns_422(client):
    token = login_as(client, "admin", "Admin123*")
    headers = {"Authorization": f"Bearer {token}"}

    res = client.post(
        "/api/users",
        headers=headers,
        json={"full_name": "A", "username": "x", "email": "not-an-email", "password": "123"},
    )
    assert res.status_code == 422
