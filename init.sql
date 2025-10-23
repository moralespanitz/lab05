-- This file is executed when the PostgreSQL container is first created
-- It ensures the database is created if it doesn't exist

-- Create database (if not exists)
SELECT 'CREATE DATABASE universidad'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'universidad')\gexec

-- Connect to the database
\c universidad

-- Note: Tables will be created by Django migrations
-- This file is mainly for initial database setup

-- Sample data will be inserted after migrations run
