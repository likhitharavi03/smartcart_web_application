# ------------------------------------
# SMARTCART_PRO CONFIG FILE (SQLite3)
# ------------------------------------

import os

# Base directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# ---------------- SECRET KEY ----------------

SECRET_KEY = "abcd1234"


# ---------------- SQLITE DATABASE ----------------
# This will create smartcart.db in your project folder

DB_NAME = os.path.join(BASE_DIR, "smartcart.db")


# ---------------- UPLOAD FOLDERS ----------------

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads", "products")

ADMIN_UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads", "admin_profiles")

USER_UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads", "user_profiles")


# ---------------- EMAIL CONFIG ----------------

MAIL_SERVER = "smtp.gmail.com"

MAIL_PORT = 587

MAIL_USE_TLS = True

MAIL_USERNAME = "likhitharavi03@gmail.com"

MAIL_PASSWORD = 'sdqs iabw enpq racm'


# ---------------- RAZORPAY CONFIG ----------------
# razoy pay key
RAZORPAY_KEY_ID = "rzp_test_SFXHvNbRR0Wasf"
RAZORPAY_KEY_SECRET = "5mRGQRQFClB1ODjNqcJ9fz0R"