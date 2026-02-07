
const { Pool } = require('pg');
const dotenv = require('dotenv');
dotenv.config();

async function testConnection() {
    console.log("DATABASE_URL present:", !!process.env.DATABASE_URL);
    const pool = new Pool({
        connectionString: process.env.DATABASE_URL,
        ssl: process.env.DATABASE_URL.includes('neon.tech') ? { rejectUnauthorized: false } : false
    });
    try {
        console.log("Attempting to connect to the database...");
        const res = await pool.query('SELECT NOW()');
        console.log("Connection successful! Server time:", res.rows[0]);

        console.log("Checking for 'user' table...");
        const tableCheck = await pool.query("SELECT EXISTS (SELECT FROM pg_tables WHERE schemaname = 'public' AND tablename  = 'user')");
        console.log("Table 'user' exists:", tableCheck.rows[0].exists);

        await pool.end();
    } catch (err) {
        console.error("Database error:", err.message);
    }
}

testConnection();
