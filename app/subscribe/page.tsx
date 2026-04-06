'use client'

import { useSession } from 'next-auth/react'
import Link from 'next/link'

export default function SubscribePage() {
  const { data: session } = useSession()

  const plans = [
    {
      name: 'Free',
      price: '$0',
      period: 'forever',
      credits: '10',
      features: [
        '10 API calls/month',
        'Basic scraper',
        'Community support',
      ],
      buttonText: 'Get Started',
      buttonLink: '/register',
      highlight: false,
    },
    {
      name: 'Basic',
      price: '$9',
      period: '/month',
      credits: '30',
      features: [
        '30 API calls/month',
        'Priority support',
        'Advanced selectors',
        'No rate limits',
      ],
      buttonText: session ? 'Subscribe' : 'Login to Subscribe',
      buttonLink: session ? '#' : '/login',
      highlight: false,
    },
    {
      name: 'Pro',
      price: '$29',
      period: '/month',
      credits: '100',
      features: [
        '100 API calls/month',
        'Priority support',
        'Advanced selectors',
        'No rate limits',
        'Custom scraper configs',
      ],
      buttonText: session ? 'Subscribe' : 'Login to Subscribe',
      buttonLink: session ? '#' : '/login',
      highlight: true,
    },
  ]

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 to-gray-800 text-white">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold mb-4">Upgrade Your Scraping</h1>
          <p className="text-xl text-gray-300">
            Choose a plan that fits your needs. More credits, more power.
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-8 max-w-5xl mx-auto">
          {plans.map((plan) => (
            <div
              key={plan.name}
              className={`rounded-2xl p-8 ${
                plan.highlight
                  ? 'bg-gradient-to-b from-blue-600 to-blue-800 ring-2 ring-blue-400'
                  : 'bg-gray-800/50'
              }`}
            >
              {plan.highlight && (
                <span className="inline-block px-3 py-1 bg-blue-400 text-blue-900 text-sm font-semibold rounded-full mb-4">
                  Most Popular
                </span>
              )}
              <h2 className="text-2xl font-bold mb-2">{plan.name}</h2>
              <div className="mb-4">
                <span className="text-4xl font-bold">{plan.price}</span>
                <span className="text-gray-300">{plan.period}</span>
              </div>
              <div className="mb-6">
                <span className="text-3xl font-bold text-blue-400">{plan.credits}</span>
                <span className="text-gray-300 ml-2">credits/month</span>
              </div>
              <ul className="space-y-3 mb-8">
                {plan.features.map((feature) => (
                  <li key={feature} className="flex items-center">
                    <svg
                      className="w-5 h-5 mr-2 text-green-400"
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M5 13l4 4L19 7"
                      />
                    </svg>
                    {feature}
                  </li>
                ))}
              </ul>
              <Link
                href={plan.buttonLink}
                className={`block text-center py-3 px-6 rounded-lg font-semibold transition ${
                  plan.highlight
                    ? 'bg-white text-blue-600 hover:bg-gray-100'
                    : 'bg-blue-600 hover:bg-blue-700'
                }`}
              >
                {plan.buttonText}
              </Link>
            </div>
          ))}
        </div>

        <div className="text-center mt-12 text-gray-400">
          <p>Need more credits? Contact us for custom enterprise plans.</p>
          <p className="mt-2">
            Payment processed securely via Lemon Squeezy
          </p>
        </div>

        <div className="mt-16 bg-gray-800/50 rounded-2xl p-8 max-w-3xl mx-auto">
          <h2 className="text-2xl font-bold mb-6 text-center">Frequently Asked Questions</h2>
          <div className="space-y-6">
            <div>
              <h3 className="font-semibold mb-2">What are credits used for?</h3>
              <p className="text-gray-300">
                Each successful API call to the scraper uses 1 credit. Failed calls do not consume credits.
              </p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">Do unused credits roll over?</h3>
              <p className="text-gray-300">
                Currently, credits reset monthly. We're working on rollover functionality.
              </p>
            </div>
            <div>
              <h3 className="font-semibold mb-2">Can I cancel anytime?</h3>
              <p className="text-gray-300">
                Yes, you can cancel your subscription at any time. You'll keep access until the end of your billing period.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
