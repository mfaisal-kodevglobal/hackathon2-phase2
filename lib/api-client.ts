// lib/api-client.ts
class ApiClient {
  private baseUrl: string;
  
  constructor() {
    // Use the Next.js API routes as the base URL
    this.baseUrl = '';
  }

  private async request(endpoint: string, options: RequestInit = {}) {
    // For client-side calls, we'll use the Next.js API routes
    // which will handle authentication and forward to the backend
    const response = await fetch(`/api${endpoint}`, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      const errorData = await response.text();
      throw new Error(errorData || `HTTP error! status: ${response.status}`);
    }
    
    return response.json();
  }

  // Task API methods
  async getTasks() {
    return this.request('/tasks');
  }

  async createTask(taskData: { title: string; description?: string; completed?: boolean }) {
    return this.request('/tasks', {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  }

  async updateTask(taskId: string, taskData: Partial<{ title: string; description?: string; completed?: boolean }>) {
    return this.request(`/tasks/${taskId}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  }

  async deleteTask(taskId: string) {
    return this.request(`/tasks/${taskId}`, {
      method: 'DELETE',
    });
  }

  async toggleTaskCompletion(taskId: string) {
    return this.request(`/tasks/${taskId}`, {
      method: 'PATCH',
    });
  }
}

export const apiClient = new ApiClient();