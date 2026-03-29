export default function Pricing() {
  const plans = [
    {
      name: "基础版",
      price: "免费",
      description: "适合个人开发者和小型项目",
      features: [
        "每月 1,000 次 API 调用",
        "基础数据分析",
        "社区支持",
        "1 个项目",
      ],
      cta: "开始使用",
      popular: false,
    },
    {
      name: "专业版",
      price: "¥99/月",
      description: "适合成长中的团队和企业",
      features: [
        "每月 50,000 次 API 调用",
        "高级数据分析",
        "优先技术支持",
        "无限项目",
        "自定义域名",
      ],
      cta: "立即升级",
      popular: true,
    },
    {
      name: "企业版",
      price: "定制",
      description: "适合大型企业和高流量应用",
      features: [
        "无限 API 调用",
        "企业级数据分析",
        "24/7 专属支持",
        "私有部署",
        "SLA 保证",
        "定制开发",
      ],
      cta: "联系我们",
      popular: false,
    },
  ]

  return (
    <section id="pricing" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl font-bold text-gray-900 mb-4">
            选择适合您的方案
          </h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            灵活的定价方案，满足不同规模的需求
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {plans.map((plan) => (
            <div
              key={plan.name}
              className={`relative p-8 rounded-2xl border-2 ${
                plan.popular
                  ? "border-primary-500 bg-primary-50"
                  : "border-gray-200 bg-white"
              }`}
            >
              {plan.popular && (
                <div className="absolute -top-4 left-1/2 transform -translate-x-1/2">
                  <span className="px-4 py-1 text-sm font-semibold text-white bg-primary-600 rounded-full">
                    最受欢迎
                  </span>
                </div>
              )}

              <div className="text-center mb-8">
                <h3 className="text-2xl font-bold text-gray-900 mb-2">
                  {plan.name}
                </h3>
                <div className="text-4xl font-bold text-primary-600 mb-2">
                  {plan.price}
                </div>
                <p className="text-gray-600">{plan.description}</p>
              </div>

              <ul className="space-y-4 mb-8">
                {plan.features.map((feature) => (
                  <li key={feature} className="flex items-center">
                    <svg
                      className="w-5 h-5 text-green-500 mr-3 flex-shrink-0"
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
                    <span className="text-gray-700">{feature}</span>
                  </li>
                ))}
              </ul>

              <button
                className={`w-full py-3 px-6 rounded-lg font-medium transition-colors ${
                  plan.popular
                    ? "bg-primary-600 text-white hover:bg-primary-700"
                    : "bg-white text-gray-900 border-2 border-gray-300 hover:border-primary-600"
                }`}
              >
                {plan.cta}
              </button>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
