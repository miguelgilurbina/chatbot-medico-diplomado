-- PostgreSQL initialization script for ChatBot Médico

-- Create extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- LangGraph checkpointer tables will be created automatically by LangGraph
-- when it first connects. This script is for any additional setup.

-- Optional: Create indexes for better performance
-- These will be created after LangGraph creates its tables

-- Grant necessary permissions
GRANT ALL PRIVILEGES ON DATABASE chatbot_medico TO postgres;

-- Log successful initialization
DO $$
BEGIN
    RAISE NOTICE 'ChatBot Médico database initialized successfully';
END $$;
