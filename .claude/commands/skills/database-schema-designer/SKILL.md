---
name: database-schema-designer
description: Design database schemas, create tables, and manage migrations with best practices.
---

# Database Schema Designer

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Use proper data types
   - Normalize tables where appropriate
   - Define primary and foreign keys

2. **Table Creation**
   - Create tables with clear naming conventions
   - Add constraints (NOT NULL, UNIQUE, INDEX)
   - Use timestamps for records
   - Optimize columns for performance

3. **Migrations**
   - Write versioned migration files
   - Support up and down migrations
   - Never modify old migrations
   - Keep schema in sync across environments

4. **Relationships**
   - One-to-one, one-to-many, many-to-many
   - Use join tables when needed
   - Enforce referential integrity
   - Cascade rules where appropriate

## Best Practices

- Use snake_case or camelCase consistently
- Never store sensitive data in plain text
- Always add indexes to foreign keys
- Avoid over-normalization
- Use migrations for every schema change
- Keep schema simple and scalable
- Document tables and relationships

## Example Structure

```sql
-- migration: create_users_table.sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
