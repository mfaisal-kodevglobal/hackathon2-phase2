'use client';

import { useAuthContext } from '../../components/AuthProvider';
import { useRouter } from 'next/navigation';

export default function ProfileContent() {
    const { session, handleSignOut, isAuthenticated } = useAuthContext();
    const router = useRouter();

    // Redirect to login if not authenticated
    if (!isAuthenticated) {
        router.push('/login');
        return null;
    }

    return (
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
                <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
                    <h3 className="text-lg leading-6 font-medium text-gray-900">User Profile</h3>
                    <p className="mt-1 max-w-2xl text-sm text-gray-500">Personal details and account information</p>
                </div>
                <div className="px-4 py-5 sm:p-6">
                    <dl className="grid grid-cols-1 gap-x-4 gap-y-8 sm:grid-cols-2">
                        <div className="sm:col-span-1">
                            <dt className="text-sm font-medium text-gray-500">Full name</dt>
                            <dd className="mt-1 text-sm text-gray-900">
                                {session?.user?.name || 'N/A'}
                            </dd>
                        </div>
                        <div className="sm:col-span-1">
                            <dt className="text-sm font-medium text-gray-500">Email address</dt>
                            <dd className="mt-1 text-sm text-gray-900">
                                {session?.user?.email}
                            </dd>
                        </div>
                        <div className="sm:col-span-1">
                            <dt className="text-sm font-medium text-gray-500">Account created</dt>
                            <dd className="mt-1 text-sm text-gray-900">
                                {session?.user?.createdAt
                                    ? new Date(session.user.createdAt).toLocaleDateString()
                                    : 'N/A'}
                            </dd>
                        </div>
                        <div className="sm:col-span-1">
                            <dt className="text-sm font-medium text-gray-500">Account status</dt>
                            <dd className="mt-1 text-sm text-gray-900">
                                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                                    Active
                                </span>
                            </dd>
                        </div>
                    </dl>
                </div>
                <div className="bg-gray-50 px-4 py-4 sm:px-6">
                    <div className="flex justify-end">
                        <button
                            onClick={handleSignOut}
                            className="ml-3 inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
                        >
                            Sign out
                        </button>
                    </div>
                </div>
            </div>
        </div>
    );
}
