
import { auth } from "../lib/auth";
import * as dotenv from "dotenv";
dotenv.config();

async function createFaisal() {
    console.log("Creating user Muhammad Faisal...");
    try {
        const user = await auth.api.signUpEmail({
            body: {
                email: "faisal@gmail.com",
                password: "Admin123",
                name: "Muhammad Faisal",
            }
        });
        console.log("User created successfully:", user);
    } catch (error) {
        // If user already exists, that's also fine
        console.error("Error/Info:", error);
    }
}

createFaisal();
