import yaml
import psycopg2
import psycopg2.extras
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

CONFIG_PATH = "config.yaml"


def load_config(path: str) -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def get_db_connection(db_cfg: dict):
    return psycopg2.connect(
        host=db_cfg["host"],
        port=db_cfg["port"],
        dbname=db_cfg["name"],
        user=db_cfg["user"],
        password=db_cfg["password"],
    )


config = load_config(CONFIG_PATH)

app = FastAPI(title="Subscription Refresh Token API")


@app.get("/refresh-token")
def get_refresh_token(subscription_id: str = Query(..., description="The subscription ID")):
    sql = config["query"]["get_refresh_token"]
    db_cfg = config["database"]

    try:
        conn = get_db_connection(db_cfg)
    except psycopg2.OperationalError as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {e}")

    try:
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(sql, {"subscription_id": subscription_id})
                row = cur.fetchone()
    except psycopg2.Error as e:
        raise HTTPException(status_code=500, detail=f"Query execution failed: {e}")
    finally:
        conn.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail=f"No subscription found for subscription_id '{subscription_id}'",
        )

    return JSONResponse(content={"subscription_id": subscription_id, "refresh_token": row["refresh_token"]})
