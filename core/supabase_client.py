# core/supabase_client.py
import os
import sys
from supabase import create_client
from dotenv import load_dotenv
from core.logger import logger

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
ANON_KEY = os.getenv("SUPABASE_ANON_KEY")

if not SUPABASE_URL or not ANON_KEY:
    logger.critical("SUPABASE_URL or SUPABASE_ANON_KEY is missing from environment variables.")
    # In a production desktop app, we might show a message box here, 
    # but for now we'll just exit to prevent undefined behavior.
    sys.exit(1)

supabase = create_client(SUPABASE_URL, ANON_KEY)

def signup(email: str, password: str):
    """Sign up a new user (email/password). Returns dict with user or error."""
    try:
        resp = supabase.auth.sign_up({"email": email, "password": password})
        return {"user": resp.user, "session": resp.session, "error": None}
    except Exception as e:
        logger.error(f"Sign-up error: {e}")
        return {"user": None, "session": None, "error": str(e)}

def signin(email: str, password: str):
    """Sign in and return session or error."""
    try:
        # Newer SDKs use sign_in_with_password
        resp = supabase.auth.sign_in_with_password({"email": email, "password": password})
        logger.info(f"Sign-in successful for: {email}")
        return {"user": resp.user, "session": resp.session, "error": None}
    except Exception as e:
        logger.error(f"Sign-in error for {email}: {e}")
        return {"user": None, "session": None, "error": str(e)}

def get_user():
    """Return currently authenticated user (if any)"""
    try:
        user = supabase.auth.get_user()
        return {"data": user}
    except Exception as e:
        return {"error": str(e)}


# core/supabase_client.py (append below your existing functions)

def find_customers(query: str, limit: int = 50):
    """
    Search customers by full_name (ILIKE) or exact card_number.
    Returns dict: {"data": [...], "error": None} or {"data": None, "error": "msg"}
    """
    try:
        q = query.strip()
        if q == "":
            resp = supabase.table("customers").select("*").order("created_at", desc=True).limit(limit).execute()
        else:
            # search by card_number exact OR name contains (case-insensitive)
            # We'll do two queries and combine unique results (card_number match first)
            by_card = supabase.table("customers").select("*").eq("card_number", q).execute()
            by_name = supabase.table("customers").select("*").ilike("full_name", f"%{q}%").limit(limit).execute()

            # combine unique by card_number
            rows = []
            seen = set()
            for r in (by_card.data or []) + (by_name.data or []):
                key = r.get("card_number")
                if key not in seen:
                    rows.append(r)
                    seen.add(key)
            return {"data": rows, "error": None}

        return {"data": resp.data or [], "error": None}
    except Exception as e:
        return {"data": None, "error": str(e)}


def get_customer_by_card(card_number: str):
    """Return single customer row dict or None."""
    try:
        resp = supabase.table("customers").select("*").eq("card_number", card_number).limit(1).execute()
        rows = resp.data or []
        return {"data": rows[0] if rows else None, "error": None}
    except Exception as e:
        return {"data": None, "error": str(e)}


def toggle_customer_status(card_number: str, new_status: bool):
    """
    Toggle (or set) is_active boolean for a customer record identified by card_number.
    new_status: True (active) or False (inactive)
    """
    try:
        resp = supabase.table("customers").update({"is_active": new_status}).eq("card_number", card_number).execute()
        # resp.data will be updated rows
        return {"data": resp.data, "error": None}
    except Exception as e:
        return {"data": None, "error": str(e)}

def insert_new_customer(card_number, full_name, phone, address, initial_balance):
    data = {
        "card_number": card_number,
        "full_name": full_name,
        "phone": phone,
        "address": address,
        "current_balance": initial_balance,
        "is_active": True
    }

    return supabase.table("customers").insert(data).execute()


def check_card_exists(card_number):
    return supabase.table("customers").select("card_number").eq("card_number", card_number).execute()

def search_customer(keyword: str):
    keyword = f"%{keyword}%"
    return (
        supabase.table("customers")
        .select("*")
        .or_(f"full_name.ilike.{keyword},card_number.ilike.{keyword}")
        .execute()
    )

def update_balance_and_log(card_number, new_balance, trans_type, amount, user_id):
    # Update customer balance
    update_res = (
        supabase.table("customers")
        .update({"current_balance": new_balance})
        .eq("card_number", card_number)
        .execute()
    )

    if update_res.data:
        # Log transaction
        supabase.table("transactions").insert({
            "card_number": card_number,
            "transaction_type": trans_type,  # "recharge" or "purchase"
            "amount": amount,
            "performed_by": user_id
        }).execute()

        return True

    return False

def get_transactions(keyword: str | None = None, limit: int = 100):
    try:
        if not keyword or keyword.strip() == "":
            resp = (
                supabase.table("transactions")
                .select("id, card_number, amount, transaction_type, timestamp, customers!inner(full_name)")
                .order("timestamp", desc=True)
                .limit(limit)
                .execute()
            )
            return resp

        q = keyword.strip()
        pattern = f"%{q}%"

        # 1️⃣ Search by exact card number match
        by_card = (
            supabase.table("transactions")
            .select("id, card_number, amount, transaction_type, timestamp, customers!inner(full_name)")
            .eq("card_number", q)
            .limit(limit)
            .execute()
        )

        # 2️⃣ Search by customer name (ILIKE)
        by_name = (
            supabase.table("transactions")
            .select("id, card_number, amount, transaction_type, timestamp, customers!inner(full_name)")
            .ilike("customers.full_name", pattern)
            .limit(limit)
            .execute()
        )

        # 3️⃣ Merge results uniquely by transaction id
        merged = []
        seen = set()
        for r in (by_card.data or []) + (by_name.data or []):
            txid = r.get("id")
            if txid not in seen:
                merged.append(r)
                seen.add(txid)

        return type("Resp", (), {"data": merged, "error": None})

    except Exception as e:
        logger.error(f"Error fetching transactions: {e}")
        return {"data": None, "error": str(e)}

def search_transactions(
    query: str = "",
    start_date: str = None,
    end_date: str = None,
    offset: int = 0,
    limit: int = 20
):
    try:
        # Normalize to avoid None.strip() crash
        query = query or ""

        # Base query
        q = (
            supabase.table("transactions")
            .select("*, customers(full_name, card_number)")
            .order("timestamp", desc=True)
            .range(offset, offset + limit - 1)
        )

        # Text filter if any
        if query.strip():
            query = query.strip()

            by_card = (
                supabase.table("transactions")
                .select("*, customers(full_name, card_number)")
                .eq("customers.card_number", query)
                .order("timestamp", desc=True)
                .range(offset, offset + limit - 1)
                .execute()
            )

            by_name = (
                supabase.table("transactions")
                .select("*, customers(full_name, card_number)")
                .ilike("customers.full_name", f"%{query}%")
                .order("timestamp", desc=True)
                .range(offset, offset + limit - 1)
                .execute()
            )

            results = (by_card.data or []) + (by_name.data or [])
            seen = set()
            unique = []
            for r in results:
                key = r.get("id")
                if key not in seen:
                    unique.append(r)
                    seen.add(key)
            return {"data": unique, "error": None}

        # Date filters
        if start_date:
            q = q.gte("timestamp", start_date)
        if end_date:
            q = q.lte("timestamp", end_date)

        resp = q.execute()
        return {"data": resp.data or [], "error": None}

    except Exception as e:
        return {"data": None, "error": str(e)}
