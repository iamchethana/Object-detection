import React, { useState } from "react";

// AuthScreens.jsx
// Single-file React component (uses Tailwind CSS classes).
// - Toggle between Sign Up and Sign In
// - Simple client-side validation
// - Clean card layout inspired by the user's sketch

export default function AuthScreens() {
  const [isSignUp, setIsSignUp] = useState(true);
  const [form, setForm] = useState({ email: "", password: "", fullName: "" });
  const [errors, setErrors] = useState({});

  function handleChange(e) {
    const { name, value } = e.target;
    setForm((s) => ({ ...s, [name]: value }));
  }

  function validate() {
    const err = {};
    if (!form.email || !/^[\w-.]+@([\w-]+\.)+[\w-]{2,4}$/.test(form.email))
      err.email = "Enter a valid email";
    if (!form.password || form.password.length < 6) err.password = "Password must be 6+ chars";
    if (isSignUp && (!form.fullName || form.fullName.length < 2)) err.fullName = "Enter your name";
    setErrors(err);
    return Object.keys(err).length === 0;
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!validate()) return;
    if (isSignUp) {
      // TODO: call sign-up API
      alert("Signed up (mock): " + form.email);
    } else {
      // TODO: call sign-in API
      alert("Signed in (mock): " + form.email);
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-white to-green-50 flex items-center justify-center p-6">
      <div className="w-full max-w-md">
        <div className="bg-white shadow-lg rounded-2xl p-8 border border-gray-100">
          <div className="text-center mb-6">
            <h1 className="text-2xl font-semibold text-gray-800">{isSignUp ? "Sign up" : "Sign in"}</h1>
            <p className="text-sm text-gray-500 mt-1">
              {isSignUp ? "Create an account to save your pantry & reduce food waste" : "Welcome back — sign in to your account"}
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="block text-xs font-medium text-gray-600 mb-1">Email</label>
              <input
                name="email"
                value={form.email}
                onChange={handleChange}
                className={w-full rounded-md border px-3 py-2 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-green-200 ${errors.email ? "border-red-300" : "border-gray-200"}}
                placeholder="you@example.com"
                type="email"
              />
              {errors.email && <p className="text-xs text-red-500 mt-1">{errors.email}</p>}
            </div>

            <div>
              <label className="block text-xs font-medium text-gray-600 mb-1">Password</label>
              <input
                name="password"
                value={form.password}
                onChange={handleChange}
                className={w-full rounded-md border px-3 py-2 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-green-200 ${errors.password ? "border-red-300" : "border-gray-200"}}
                placeholder="Enter password"
                type="password"
              />
              {errors.password && <p className="text-xs text-red-500 mt-1">{errors.password}</p>}
            </div>

            {isSignUp && (
              <div>
                <label className="block text-xs font-medium text-gray-600 mb-1">Full Name</label>
                <input
                  name="fullName"
                  value={form.fullName}
                  onChange={handleChange}
                  className={w-full rounded-md border px-3 py-2 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-green-200 ${errors.fullName ? "border-red-300" : "border-gray-200"}}
                  placeholder="Your full name"
                  type="text"
                />
                {errors.fullName && <p className="text-xs text-red-500 mt-1">{errors.fullName}</p>}
              </div>
            )}

            <button
              type="submit"
              className="w-full bg-green-600 text-white rounded-xl py-2 font-medium shadow-sm hover:bg-green-700 transition"
            >
              {isSignUp ? "Create account" : "Sign in"}
            </button>
          </form>

          <div className="mt-4 text-center text-sm text-gray-600">
            {isSignUp ? (
              <>
                Already signed up?{' '}
                <button onClick={() => { setIsSignUp(false); setErrors({}); }} className="text-green-600 font-medium hover:underline">Sign in</button>
              </>
            ) : (
              <>
                Not signed in?{' '}
                <button onClick={() => { setIsSignUp(true); setErrors({}); }} className="text-green-600 font-medium hover:underline">Sign up</button>
              </>
            )}
          </div>

          <div className="mt-6 text-xs text-gray-400 text-center">
            By continuing you agree to our <span className="underline">Terms</span> and <span className="underline">Privacy Policy</span>.
          </div>
        </div>

        {/* small helper preview box that mirrors the sketch style */}
        <div className="mt-6 text-center text-sm text-gray-500">
          <div className="inline-block text-left bg-white border border-gray-100 rounded-lg p-3 shadow-sm">
            <p className="text-xs">Sketch-inspired layout — centered card, stacked fields, and a toggle between Sign up / Sign in.</p>
          </div>
        </div>
      </div>
    </div>
  );
}