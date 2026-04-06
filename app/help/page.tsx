import { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Help & FAQ - 爬虫辅助工具',
  description: 'Learn how to use the web scraper API, understand credits, and get answers to common questions.',
}

export default function HelpPage() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 to-gray-800 text-white">
      <div className="container mx-auto px-4 py-16">
        <h1 className="text-4xl font-bold mb-8 text-center">Help & FAQ</h1>

        <div className="max-w-3xl mx-auto space-y-8">
          {/* API Usage */}
          <section className="bg-gray-800/50 rounded-2xl p-8">
            <h2 className="text-2xl font-bold mb-4">🔌 API Usage</h2>
            
            <div className="space-y-6">
              <div>
                <h3 className="font-semibold text-lg mb-2">Basic Scraper API</h3>
                <p className="text-gray-300 mb-4">
                  Send a POST request to <code className="bg-gray-700 px-2 py-1 rounded">/api/scrape</code> with the following JSON body:
                </p>
                <pre className="bg-gray-900 p-4 rounded-lg overflow-x-auto text-sm">
{`{
  "url": "https://example.com",
  "selector": "h1, p, .content"
}`}
                </pre>
                <p className="text-gray-300 mt-4">
                  Response: <code className="bg-gray-700 px-2 py-1 rounded">{"{ \"status\": \"success\", \"data\": [...] }"}</code>
                </p>
              </div>

              <div>
                <h3 className="font-semibold text-lg mb-2">JavaScript Example</h3>
                <pre className="bg-gray-900 p-4 rounded-lg overflow-x-auto text-sm">
{`async function scrapeWebsite(url, selector) {
  const response = await fetch('/api/scrape', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url, selector }),
  });
  const result = await response.json();
  if (result.status === 'success') {
    console.log('Extracted:', result.data);
  }
  return result;
}`}
                </pre>
              </div>

              <div>
                <h3 className="font-semibold text-lg mb-2">cURL Example</h3>
                <pre className="bg-gray-900 p-4 rounded-lg overflow-x-auto text-sm">
{`curl -X POST https://your-domain.com/api/scrape \\
  -H "Content-Type: application/json" \\
  -d '{"url": "https://example.com", "selector": "h1"}'`}
                </pre>
              </div>
            </div>
          </section>

          {/* Credits FAQ */}
          <section className="bg-gray-800/50 rounded-2xl p-8">
            <h2 className="text-2xl font-bold mb-4">💰 Credits & Billing</h2>
            
            <div className="space-y-4">
              <details className="group">
                <summary className="font-semibold cursor-pointer list-none">
                  <span className="mr-2">▶</span>
                  What are credits?
                </summary>
                <p className="ml-6 mt-2 text-gray-300">
                  Credits are used to make API calls. Each successful scrape request consumes 1 credit.
                  Failed requests do not consume credits.
                </p>
              </details>

              <details className="group">
                <summary className="font-semibold cursor-pointer list-none">
                  <span className="mr-2">▶</span>
                  How do I get more credits?
                </summary>
                <p className="ml-6 mt-2 text-gray-300">
                  Sign up for a free account to get 10 credits/month. Upgrade to Basic (30 credits) or Pro (100 credits) 
                  for more usage.
                </p>
              </details>

              <details className="group">
                <summary className="font-semibold cursor-pointer list-none">
                  <span className="mr-2">▶</span>
                  Do credits roll over?
                </summary>
                <p className="ml-6 mt-2 text-gray-300">
                  Currently credits reset monthly. We're working on rollover functionality for subscribers.
                </p>
              </details>

              <details className="group">
                <summary className="font-semibold cursor-pointer list-none">
                  <span className="mr-2">▶</span>
                  Can I cancel anytime?
                </summary>
                <p className="ml-6 mt-2 text-gray-300">
                  Yes! Cancel anytime from your account settings. You'll keep access until the end of your billing period.
                </p>
              </details>
            </div>
          </section>

          {/* Common Selectors */}
          <section className="bg-gray-800/50 rounded-2xl p-8">
            <h2 className="text-2xl font-bold mb-4">🎯 Common CSS Selectors</h2>
            
            <div className="overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-gray-700">
                    <th className="py-2 px-4">Selector</th>
                    <th className="py-2 px-4">Description</th>
                    <th className="py-2 px-4">Example</th>
                  </tr>
                </thead>
                <tbody className="text-gray-300">
                  <tr className="border-b border-gray-700/50">
                    <td className="py-2 px-4 font-mono text-sm">h1, h2, h3</td>
                    <td className="py-2 px-4">Headings</td>
                    <td className="py-2 px-4">Extract all headings</td>
                  </tr>
                  <tr className="border-b border-gray-700/50">
                    <td className="py-2 px-4 font-mono text-sm">p</td>
                    <td className="py-2 px-4">Paragraphs</td>
                    <td className="py-2 px-4">Main content text</td>
                  </tr>
                  <tr className="border-b border-gray-700/50">
                    <td className="py-2 px-4 font-mono text-sm">.classname</td>
                    <td className="py-2 px-4">CSS class</td>
                    <td className="py-2 px-4">.article-body</td>
                  </tr>
                  <tr className="border-b border-gray-700/50">
                    <td className="py-2 px-4 font-mono text-sm">#id</td>
                    <td className="py-2 px-4">Element ID</td>
                    <td className="py-2 px-4">#main-content</td>
                  </tr>
                  <tr className="border-b border-gray-700/50">
                    <td className="py-2 px-4 font-mono text-sm">a[href]</td>
                    <td className="py-2 px-4">Links with href</td>
                    <td className="py-2 px-4">Extract all URLs</td>
                  </tr>
                  <tr>
                    <td className="py-2 px-4 font-mono text-sm">img[src]</td>
                    <td className="py-2 px-4">Images</td>
                    <td className="py-2 px-4">Extract image URLs</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          {/* Troubleshooting */}
          <section className="bg-gray-800/50 rounded-2xl p-8">
            <h2 className="text-2xl font-bold mb-4">🛠️ Troubleshooting</h2>
            
            <div className="space-y-4">
              <div>
                <h3 className="font-semibold text-red-400">"Rate limit exceeded"</h3>
                <p className="text-gray-300 mt-1">
                  You've reached your monthly credit limit. Upgrade your plan or wait for credits to reset.
                </p>
              </div>
              
              <div>
                <h3 className="font-semibold text-red-400">"Failed to fetch page"</h3>
                <p className="text-gray-300 mt-1">
                  The target website may be blocking scrapers, or the URL is invalid. Try a different URL.
                </p>
              </div>
              
              <div>
                <h3 className="font-semibold text-red-400">"Empty result"</h3>
                <p className="text-gray-300 mt-1">
                  The CSS selector didn't match any elements. Check if the selector is correct for the page structure.
                </p>
              </div>
            </div>
          </section>

          {/* Contact */}
          <section className="bg-gray-800/50 rounded-2xl p-8 text-center">
            <h2 className="text-2xl font-bold mb-4">Need More Help?</h2>
            <p className="text-gray-300 mb-4">
              Contact us for custom solutions, enterprise plans, or technical support.
            </p>
            <a
              href="mailto:support@your-domain.com"
              className="inline-block bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 px-8 rounded-lg transition"
            >
              Contact Support
            </a>
          </section>
        </div>
      </div>
    </div>
  )
}
