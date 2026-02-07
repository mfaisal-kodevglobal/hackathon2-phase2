
import { auth } from "../lib/auth";
import * as dotenv from "dotenv";
import { Pool } from "pg";
dotenv.config();

async function initDb() {
    console.log("Starting DB initialization...");
    console.log("DATABASE_URL present:", !!process.env.DATABASE_URL);

    try {
        // @ts-ignore
        const schema = await auth.db.getSchema();
        console.log("Schema generated.");

        const pool = new Pool({
            connectionString: process.env.DATABASE_URL,
            ssl: process.env.DATABASE_URL?.includes('neon.tech') ? { rejectUnauthorized: false } : false
        });

        console.log("Applying schema to database...");
        await pool.query(schema);
        console.log("Schema applied successfully!");
        await pool.end();
    } catch (error) {
        console.error("Failed to initialize database:", error);
    }
}

initDb();
