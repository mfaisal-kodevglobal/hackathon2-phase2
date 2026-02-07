
const { auth } = require("../lib/auth");
const dotenv = require("dotenv");
dotenv.config();

async function main() {
    try {
        console.log("Creating user...");
        const user = await auth.api.signUpEmail({
            body: {
                email: "faisal@gmail.com",
                password: "Admin123",
                name: "Muhammad Faisal",
            }
        });
        console.log("User created:", user);
    } catch (error) {
        console.error("Error creating user:", error);
    }
}

main();
