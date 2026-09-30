import React, { useState } from 'react';
import { auth } from '../firebase';
import { signInWithEmailAndPassword, createUserWithEmailAndPassword } from 'firebase/auth';
import { useNavigate } from 'react-router-dom';

export default function Login() {
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    try {
      if (isLogin) {
        await signInWithEmailAndPassword(auth, email, password);
      } else {
        await createUserWithEmailAndPassword(auth, email, password);
      }
      navigate('/dashboard');
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <div className="min-h-screen bg-background flex flex-col items-center justify-center p-4">
      <div className="max-w-md w-full bg-surface-container p-8 rounded-3xl shadow-xl border border-surface-container-highest">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-display-xl text-primary font-bold mb-2">ProjectMate</h1>
          <p className="text-on-surface-variant font-body-md">Because group projects shouldn't depend on one person.</p>
        </div>

        {error && <div className="bg-error-container text-on-error px-4 py-3 rounded-xl mb-6 text-sm">{error}</div>}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-label-md text-on-surface-variant mb-1">Email</label>
            <input 
              type="email" 
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full bg-surface-container-high border border-outline-variant rounded-xl px-4 py-3 text-on-surface focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-all"
              placeholder="student@university.edu"
            />
          </div>
          <div>
            <label className="block text-label-md text-on-surface-variant mb-1">Password</label>
            <input 
              type="password" 
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full bg-surface-container-high border border-outline-variant rounded-xl px-4 py-3 text-on-surface focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-all"
              placeholder="••••••••"
            />
          </div>
          <button 
            type="submit"
            className="w-full bg-primary text-on-primary font-label-lg py-3.5 rounded-full shadow-[0_4px_0_0_#6d3bd7] hover:-translate-y-0.5 active:translate-y-1 active:shadow-none transition-all mt-4"
          >
            {isLogin ? 'ACTIVATE MISSION CONTROL' : 'INITIALIZE ACCOUNT'}
          </button>
        </form>

        <div className="mt-6 text-center">
          <button 
            onClick={() => setIsLogin(!isLogin)}
            className="text-primary hover:text-primary-fixed text-sm font-label-md transition-colors"
          >
            {isLogin ? "New recruit? Create an account." : "Already in the system? Log in."}
          </button>
        </div>
      </div>
    </div>
  );
}
