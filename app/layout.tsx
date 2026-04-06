import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { SessionProvider } from "@/components/SessionProvider";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  metadataBase: new URL(process.env.NEXTAUTH_URL || 'https://your-domain.com'),
  title: {
    default: '爬虫辅助工具 - 企业级网页爬虫服务',
    template: '%s | 爬虫辅助工具',
  },
  description: '使用 AI 驱动的网页爬虫服务，支持 CSS 选择器提取、JavaScript 逆向、快手 sigi3 计算。免费注册即可使用。',
  keywords: ['网页爬虫', 'web scraper', 'CSS selector', '快手 sigi3', '数据提取', '自动化'],
  authors: [{ name: '爬虫辅助工具' }],
  creator: '爬虫辅助工具',
  openGraph: {
    type: 'website',
    locale: 'zh_CN',
    url: '/',
    siteName: '爬虫辅助工具',
    title: '爬虫辅助工具 - 企业级网页爬虫服务',
    description: '使用 AI 驱动的网页爬虫服务，支持 CSS 选择器提取、JavaScript 逆向、快手 sigi3 计算。',
    images: [
      {
        url: '/og-image.png',
        width: 1200,
        height: 630,
        alt: '爬虫辅助工具',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    title: '爬虫辅助工具 - 企业级网页爬虫服务',
    description: '使用 AI 驱动的网页爬虫服务，支持 CSS 选择器提取、JavaScript 逆向、快手 sigi3 计算。',
    images: ['/og-image.png'],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN">
      <body className={inter.className}>
        <SessionProvider>
          {children}
        </SessionProvider>
      </body>
    </html>
  );
}
