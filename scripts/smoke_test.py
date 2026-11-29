"""Smoke test du conteneur TaskManager.

Usage : python scripts/smoke_test.py <url_de_base> <fichier_resultat> [--simulate-failure]

Chaque verification affiche PASSED ou FAILED ; le resultat global est ecrit
dans <fichier_resultat>. Code de sortie 0 = PASSED, 1 = FAILED.
Uniquement la bibliotheque standard (aucune dependance).
"""
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime


def wait_until_up(base_url, attempts=15, delay=2):
    for i in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(base_url + "/", timeout=3):
                return True
        except Exception:
            print(f"  tentative {i}/{attempts} : application pas encore prete...")
            time.sleep(delay)
    return False


def get(url):
    with urllib.request.urlopen(url, timeout=5) as r:
        return r.status, r.read().decode("utf-8", errors="replace")


def post(url, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=body, method="POST")
    with urllib.request.urlopen(req, timeout=5) as r:  # suit la redirection 302
        return r.status, r.read().decode("utf-8", errors="replace")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    base_url = sys.argv[1].rstrip("/")
    out_file = sys.argv[2]
    simulate_failure = "--simulate-failure" in sys.argv

    marker = f"smoke-{int(time.time())}"
    checks = []

    def check(name, fn):
        try:
            ok, detail = fn()
        except Exception as e:  # erreur reseau, 404, 500...
            ok, detail = False, repr(e)
        status = "PASSED" if ok else "FAILED"
        checks.append((name, status, detail))
        print(f"[{status}] {name} - {detail}")

    print(f"Smoke test sur {base_url}")
    up = wait_until_up(base_url)
    check("Application joignable", lambda: (up, "repond sur /" if up else "aucune reponse"))

    def home():
        code, html = get(base_url + "/")
        return code == 200, f"HTTP {code}"

    def add_task():
        code, html = post(base_url + "/add", {"title": marker})
        return code == 200 and marker in html, f"HTTP {code}, tache visible={marker in html}"

    def missing_route():
        code, _ = get(base_url + "/route-inexistante")
        return code == 200, f"HTTP {code}"

    check("GET / renvoie 200", home)
    check("POST /add cree une tache visible", add_task)
    if simulate_failure:
        check("Echec simule (demo)", missing_route)

    global_status = "PASSED" if all(s == "PASSED" for _, s, _ in checks) else "FAILED"

    lines = [
        "SMOKE TEST REPORT",
        f"Date   : {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Cible  : {base_url}",
        "-" * 50,
    ]
    lines += [f"[{s}] {n} - {d}" for n, s, d in checks]
    lines += ["-" * 50, f"RESULTAT GLOBAL : {global_status}"]
    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"RESULTAT GLOBAL : {global_status}")
    return 0 if global_status == "PASSED" else 1


if __name__ == "__main__":
    sys.exit(main())
