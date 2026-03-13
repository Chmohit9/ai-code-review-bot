from database.db import get_connection


def save_report(repo, pr, score, issues):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO reports(repo,pr,score,issues) VALUES(?,?,?,?)",
        (repo,pr,score,issues)
    )

    conn.commit()
    conn.close()


def get_reports():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT repo,pr,score,issues FROM reports")

    rows = cur.fetchall()

    conn.close()

    result = []

    for r in rows:
        result.append({
            "repo":r[0],
            "pr":r[1],
            "score":r[2],
            "issues":r[3]
        })

    return result