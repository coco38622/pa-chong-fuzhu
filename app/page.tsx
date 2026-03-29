import Navbar from "@/components/Navbar"
import Hero from "@/components/Hero"
import Pricing from "@/components/Pricing"
import ScrapeForm from "@/components/ScrapeForm"
import KuaishouSigi3 from "@/components/KuaishouSigi3"

export default function Home() {
  return (
    <div className="min-h-screen">
      <Navbar />
      <main>
        <Hero />
        <ScrapeForm />
        <KuaishouSigi3 />
        <Pricing />
      </main>
      <footer className="bg-gray-900 text-white py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <h3 className="text-lg font-semibold mb-4">EnterpriseApp</h3>
              <p className="text-gray-400">
                构建现代化的企业级应用
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">产品</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white">功能特性</a></li>
                <li><a href="#" className="hover:text-white">定价方案</a></li>
                <li><a href="#" className="hover:text-white">API 文档</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">公司</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white">关于我们</a></li>
                <li><a href="#" className="hover:text-white">联系方式</a></li>
                <li><a href="#" className="hover:text-white">加入我们</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">支持</h4>
              <ul className="space-y-2 text-gray-400">
                <li><a href="#" className="hover:text-white">帮助中心</a></li>
                <li><a href="#" className="hover:text-white">社区论坛</a></li>
                <li><a href="#" className="hover:text-white">状态监控</a></li>
              </ul>
            </div>
          </div>
          <div className="mt-8 pt-8 border-t border-gray-800 text-center text-gray-400">
            <p>&copy; 2025 EnterpriseApp. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
