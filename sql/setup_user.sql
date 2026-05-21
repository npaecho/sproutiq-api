CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE users (

    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    username VARCHAR(255) UNIQUE NOT NULL,

    password_hash TEXT NOT NULL,

    phone_number VARCHAR(30),

    totp_secret TEXT,

    recovery_codes JSONB,

    failed_attempts INTEGER NOT NULL DEFAULT 0,

    lockout_until TIMESTAMPTZ,

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    is_2fa_enabled BOOLEAN NOT NULL DEFAULT FALSE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    last_login_at TIMESTAMPTZ
);