-- HR Recommendation System - Database Schema
-- Execute this in your Supabase SQL Editor

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Employees Table
CREATE TABLE IF NOT EXISTS gp_employees (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    department VARCHAR(100),
    current_position VARCHAR(255),
    hire_date DATE,
    skills JSONB DEFAULT '[]'::jsonb,
    annual_reviews JSONB DEFAULT '[]'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Positions Table
CREATE TABLE IF NOT EXISTS gp_positions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(255) NOT NULL,
    department VARCHAR(100),
    domain VARCHAR(50) NOT NULL CHECK (domain IN ('technology', 'organization', 'research')),
    required_skills JSONB DEFAULT '[]'::jsonb,
    description TEXT,
    status VARCHAR(50) DEFAULT 'open' CHECK (status IN ('open', 'closed', 'filled')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Recommendations Table
CREATE TABLE IF NOT EXISTS gp_recommendations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    employee_id UUID NOT NULL REFERENCES gp_employees(id) ON DELETE CASCADE,
    position_id UUID NOT NULL REFERENCES gp_positions(id) ON DELETE CASCADE,
    agent_type VARCHAR(50) NOT NULL CHECK (agent_type IN ('technology', 'organization', 'research')),
    analysis JSONB NOT NULL,
    match_score DECIMAL(3,2) CHECK (match_score >= 0 AND match_score <= 1),
    status VARCHAR(50) DEFAULT 'pending' CHECK (status IN ('pending', 'accepted', 'rejected', 'reviewed')),
    recommended_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_employees_email ON gp_employees(email);
CREATE INDEX IF NOT EXISTS idx_employees_department ON gp_employees(department);
CREATE INDEX IF NOT EXISTS idx_positions_domain ON gp_positions(domain);
CREATE INDEX IF NOT EXISTS idx_positions_status ON gp_positions(status);
CREATE INDEX IF NOT EXISTS idx_recommendations_employee ON gp_recommendations(employee_id);
CREATE INDEX IF NOT EXISTS idx_recommendations_position ON gp_recommendations(position_id);
CREATE INDEX IF NOT EXISTS idx_recommendations_agent ON gp_recommendations(agent_type);

-- Updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply updated_at triggers
CREATE TRIGGER update_employees_updated_at BEFORE UPDATE ON gp_employees
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_positions_updated_at BEFORE UPDATE ON gp_positions
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Comments for documentation
COMMENT ON TABLE gp_employees IS 'Stores employee profiles with skills and annual reviews';
COMMENT ON TABLE gp_positions IS 'Stores open positions categorized by domain (technology, organization, research)';
COMMENT ON TABLE gp_recommendations IS 'Stores AI-generated recommendations matching employees to positions';
COMMENT ON COLUMN gp_employees.skills IS 'Array of skill objects: [{"name": "Python", "level": "expert", "years": 5}]';
COMMENT ON COLUMN gp_employees.annual_reviews IS 'Array of review objects: [{"year": 2024, "rating": 4.5, "feedback": "..."}]';
COMMENT ON COLUMN gp_positions.required_skills IS 'Array of required skill objects matching employee skills format';
COMMENT ON COLUMN gp_recommendations.analysis IS 'Structured analysis from AI agent: {"strengths": [], "gaps": [], "reasoning": "..."}';
