// app/api/tasks/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { auth } from '@/lib/auth';

export async function GET(request: NextRequest) {
  try {
    const session = await auth.api.getSession({
      headers: request.headers
    });

    if (!session) {
      return NextResponse.json({ error: 'Unauthorized: No valid session' }, { status: 401 });
    }

    const backendUrl = process.env.BACKEND_API_URL || 'http://127.0.0.1:8000';
    console.log(`[Next.js API] GET tasks -> ${backendUrl}`);

    const backendResponse = await fetch(`${backendUrl}/api/tasks/`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${session.session.token}`,
        'Content-Type': 'application/json',
      },
    });

    if (!backendResponse.ok) {
      const errorData = await backendResponse.text();
      console.error(`[Next.js API] Backend error (${backendResponse.status}):`, errorData);
      return NextResponse.json({ error: `Backend error: ${errorData}` }, { status: backendResponse.status });
    }

    const tasks = await backendResponse.json();
    return NextResponse.json(tasks);
  } catch (error) {
    console.error('Error in tasks GET route:', error);
    return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
  }
}

export async function POST(request: NextRequest) {
  try {
    const session = await auth.api.getSession({
      headers: request.headers
    });

    if (!session) {
      return NextResponse.json({ error: 'Unauthorized: No valid session' }, { status: 401 });
    }

    const requestData = await request.json();
    const backendUrl = process.env.BACKEND_API_URL || 'http://127.0.0.1:8000';
    console.log(`[Next.js API] POST tasks -> ${backendUrl}`);

    const backendResponse = await fetch(`${backendUrl}/api/tasks/`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${session.session.token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(requestData),
    });

    if (!backendResponse.ok) {
      const errorData = await backendResponse.text();
      console.error(`[Next.js API] Backend error (${backendResponse.status}):`, errorData);
      return NextResponse.json({ error: `Backend error: ${errorData}` }, { status: backendResponse.status });
    }

    const result = await backendResponse.json();
    return NextResponse.json(result);
  } catch (error) {
    console.error('Error in tasks POST route:', error);
    return NextResponse.json({ error: 'Internal server error' }, { status: 500 });
  }
}