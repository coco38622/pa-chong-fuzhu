"use client"

import { useState } from "react"

export default function KuaishouSigi3() {
  const [sigi3, setSigi3] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleGetSigi3 = async () => {
    setError(null)
    setSigi3(null)
    setLoading(true)

    try {
      const response = await fetch("/api/kwaishou/sig3", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
      })

      const data = await response.json()

      if (data.status === "success") {
        setSigi3(data.__NS_sig3)
      } else {
        setError(data.message || "获取 sigi3 失败")
      }
    } catch (err) {
      setError("网络请求失败，请稍后重试")
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="py-16 bg-primary-50">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-12">
          <h2 className="text-3xl font-bold text-gray-900 mb-4">
            快手 sigi3 参数获取
          </h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            点击按钮获取快手网页端 sigi3 参数
          </p>
        </div>

        <div className="bg-white p-8 rounded-xl shadow-sm border border-gray-200">
          <div className="flex flex-col items-center space-y-6">
            <button
              onClick={handleGetSigi3}
              disabled={loading}
              className="px-8 py-3 text-base font-medium text-white bg-primary-600 rounded-lg hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              {loading ? "获取中..." : "获取 sigi3 参数"}
            </button>

            {error && (
              <div className="w-full bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
                {error}
              </div>
            )}

            {sigi3 && (
              <div className="w-full bg-green-50 border border-green-200 rounded-lg p-4">
                <code className="text-sm text-gray-800 font-mono break-all">
                  __NS_sig3={sigi3}
                </code>
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  )
}
