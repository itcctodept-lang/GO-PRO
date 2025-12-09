# HR Recommendation System

An AI-powered HR recommendation system that matches employees with open positions using specialized agents powered by Cohere AI.

## Overview

This system uses three specialized AI agents to analyze employee profiles and recommend suitable positions:
- **Technology Agent**: Matches technical positions based on programming skills, tools, and technical expertise
- **Organization Agent**: Matches management/organizational roles based on leadership, strategic planning, and soft skills
- **Research Agent**: Matches research positions based on academic background, publications, and research methodology

## Architecture

```
┌─────────────────┐
│   FastAPI App   │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼───┐ ┌──▼──────┐
│Supabase│ │ Cohere  │
│  DB    │ │   AI    │
└────────┘ └─────────┘
```

**Components:**
- **Database**: Supabase (PostgreSQL) with 3 tables: `employees`, `positions`, `recommendations`
- **AI Model**: Cohere Command-R-Plus for intelligent matching
- **Backend**: FastAPI with Python 3.9+
- **Agents**: 3 specialized agents with domain-specific prompts

## Setup

### 1. Prerequisites

- Python 3.9 or higher
- Supabase account and project
- Cohere API key

### 2. Install Dependencies

```bash
cd /Users/amiramcto/gopro
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
COHERE_API_KEY=your-cohere-api-key
```

### 4. Set Up Database

Run the SQL scripts in your Supabase SQL Editor:

1. First, run `schema.sql` to create tables
2. Then, run `sample_data.sql` to populate test data

### 5. Run the Application

```bash
python main.py
```

Or with uvicorn:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Get All Employees
```
GET /employees
```

### Get Specific Employee
```
GET /employees/{employee_id}
```

### Get All Positions
```
GET /positions?domain=technology&status=open
```

### Generate Recommendations
```
POST /recommend/{employee_id}
Body: {
  "domains": ["technology", "organization", "research"]  // optional
}
```

### Get Employee Recommendations
```
GET /recommendations/{employee_id}
```

### Update Recommendation Status
```
PATCH /recommendations/{recommendation_id}/status?status=accepted
```

## API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Usage Example

### 1. Generate Recommendations for an Employee

```bash
curl -X POST "http://localhost:8000/recommend/{employee_id}" \
  -H "Content-Type: application/json"
```

### 2. View Recommendations

```bash
curl "http://localhost:8000/recommendations/{employee_id}"
```

## Data Structure

### Employee Skills Format
```json
{
  "name": "Python",
  "level": "expert",
  "years": 5
}
```

### Recommendation Analysis Format
```json
{
  "strengths": ["Strong ML background", "5+ years Python"],
  "gaps": ["Limited cloud experience"],
  "reasoning": "Excellent technical fit with minor gaps...",
  "key_qualifications": ["ML expertise", "Team leadership"],
  "development_areas": ["AWS certification recommended"]
}
```

## Agent System

Each agent has:
- **System Prompt**: Domain-specific instructions and position listings
- **Matching Logic**: Skill-based scoring algorithm
- **AI Analysis**: Cohere-powered detailed analysis

### Technology Agent
Focuses on: Technical skills, programming languages, tools, system design, DevOps

### Organization Agent
Focuses on: Leadership, strategic planning, stakeholder management, change management

### Research Agent
Focuses on: Research methodology, publications, statistical analysis, innovation

## Testing

Run tests with pytest:
```bash
pytest tests/ -v
```

## Project Structure

```
gopro/
├── main.py                 # FastAPI application
├── config.py              # Configuration management
├── database.py            # Supabase client wrapper
├── models.py              # Pydantic data models
├── requirements.txt       # Python dependencies
├── schema.sql            # Database schema
├── sample_data.sql       # Sample test data
├── .env.example          # Environment template
├── agents/
│   ├── __init__.py
│   ├── base_agent.py     # Base agent class
│   ├── technology_agent.py
│   ├── organization_agent.py
│   └── research_agent.py
└── tests/
    ├── test_agents.py
    └── test_api.py
```

## How It Works

1. **Employee Profile**: System retrieves employee data including skills and reviews
2. **Position Fetching**: Gets open positions filtered by domain
3. **Agent Selection**: Routes to appropriate agent(s) based on position domain
4. **Analysis**: Agent uses Cohere AI to analyze match quality
5. **Scoring**: Calculates match score based on skills and performance
6. **Storage**: Saves recommendations with detailed analysis to database

## License

MIT
