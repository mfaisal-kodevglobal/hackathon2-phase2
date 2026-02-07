
import { auth } from "../lib/auth";
import fs from "fs";
import * as dotenv from "dotenv";
dotenv.config();

async function generateSchema() {
    try {
        console.log("Generating schema...");
        const schema = await auth.db.getSchema();
        console.log("Schema generated successfully.");
        fs.writeFileSync("schema.sql", schema);
        console.log("Schema saved to schema.sql");
    } catch (error) {
        console.error("Error generating schema:", error);
    }
}

generateSchema();
