// app/layout.tsx
import { AuthProvider } from '../components/AuthProvider';
import Header from '../components/Header';
import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'A secure todo application with authentication',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>
          <div className="flex flex-col min-h-screen">
            <Header />
            <main className="flex-grow">
              {children}
            </main>
            <footer className="bg-white border-t">
              <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                <div className="md:flex md:items-center md:justify-between">
                  <div className="flex justify-center md:justify-start space-x-6">
                    <a href="/about" className="text-gray-400 hover:text-gray-500">
                      About
                    </a>
                  </div>
                  <div className="mt-4 md:mt-0 md:order-1">
                    <p className="text-center text-sm text-gray-500">
                      &copy; {new Date().getFullYear()} Todo App. All rights reserved.
                    </p>
                  </div>
                </div>
              </div>
            </footer>
          </div>
        </AuthProvider>
      </body>
    </html>
  );
}