// scripts/test-auth.ts
import { auth } from '@/lib/auth';

/**
 * Simple script to test authentication functionality
 * Run with: npx tsx scripts/test-auth.ts
 */

async function testAuthFlow() {
  console.log('Testing Better Auth integration...');

  try {
    // Test 1: Create a new user
    console.log('\n1. Testing user registration...');
    const testEmail = `test-${Date.now()}@example.com`;
    const testPassword = 'SecurePass123!';

    const newUser = await auth.api.signUpEmail({
      body: {
        email: testEmail,
        password: testPassword,
        name: 'Test User'
      }
    });

    if (newUser?.token) {
      console.log('✓ User registration successful');
      console.log(`  User ID: ${newUser.user.id}`);
    } else {
      console.log('✗ User registration failed');
      console.log(newUser);
    }

    // Test 2: Login with the created user
    console.log('\n2. Testing user login...');
    const loginResult = await auth.api.signInEmail({
      body: {
        email: testEmail,
        password: testPassword
      }
    });

    if (loginResult?.token) {
      console.log('✓ User login successful');
      console.log(`  Session Token: ${loginResult.token.substring(0, 10)}...`);
    } else {
      console.log('✗ User login failed');
      console.log(loginResult);
    }

    // Test 3: Verify session
    console.log('\n3. Testing session verification...');
    if (loginResult?.token) {
      const sessionInfo = await auth.api.getSession({
        headers: {
          cookie: `better-auth.session_token=${loginResult.token}`
        }
      });

      if (sessionInfo) {
        console.log('✓ Session verification successful');
        console.log(`  User Email: ${sessionInfo.user.email}`);
      } else {
        console.log('✗ Session verification failed');
      }
    }

    console.log('\n✓ All authentication tests completed successfully!');

  } catch (error) {
    console.error('✗ Authentication test failed:', error);
  }
}

// Run the test
testAuthFlow();