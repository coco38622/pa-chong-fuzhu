import { NextRequest, NextResponse } from "next/server"

// 全局变量：缓存相关
let cachedSig3: string | null = null
let lastFetchTime: number | null = null
const CACHE_TTL = 5 * 60 * 1000 // 缓存有效期：5分钟（毫秒）
const PRE_REFRESH_TIME = 1 * 60 * 1000 // 预刷新时间：1分钟（毫秒）

/**
 * 从 FastAPI 服务获取 sig3 参数
 * @param url 目标 URL
 * @returns sig3 参数
 */
async function fetchSig3FromService(url: string): Promise<string> {
  try {
    const requestData = { url }
    
    // 使用 AbortController 实现 10 秒超时
    const controller = new AbortController()
    const timeoutId = setTimeout(() => controller.abort(), 10000) // 10秒超时
    
    try {
      const response = await fetch("http://localhost:8000/get_sig3", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(requestData),
        signal: controller.signal, // 绑定 AbortController 的 signal
      })
      
      // 清除超时计时器
      clearTimeout(timeoutId)

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}))
        throw new Error(errorData.detail || `FastAPI 服务返回错误: ${response.status}`)
      }

      const data = await response.json()
      
      if (data.status === "success" && data.__NS_sig3) {
        return data.__NS_sig3
      } else {
        throw new Error(data.message || "获取 sigi3 失败")
      }
    } catch (error: any) {
      // 清除超时计时器
      clearTimeout(timeoutId)
      
      // 捕获 AbortError，抛出友好的超时错误
      if (error.name === "AbortError") {
        throw new Error("请求超时")
      }
      throw error
    }
  } catch (error) {
    console.error("请求 FastAPI 服务失败:", error)
    throw error
  }
}

/**
 * 后台刷新 sig3 缓存
 */
async function refreshSig3InBackground(url: string): Promise<void> {
  try {
    const newSig3 = await fetchSig3FromService(url)
    cachedSig3 = newSig3
    lastFetchTime = Date.now()
    console.log("✅ 后台刷新 sig3 缓存成功")
  } catch (error) {
    console.error("❌ 后台刷新 sig3 缓存失败:", error)
    // 后台刷新失败不影响用户使用
  }
}

/**
 * 检查缓存是否新鲜
 */
function isCacheFresh(): boolean {
  if (!lastFetchTime) return false
  const now = Date.now()
  return (now - lastFetchTime) < CACHE_TTL
}

/**
 * 检查是否需要预刷新
 */
function shouldPreRefresh(): boolean {
  if (!lastFetchTime) return false
  const now = Date.now()
  return (CACHE_TTL - (now - lastFetchTime)) < PRE_REFRESH_TIME
}

export async function POST(req: NextRequest) {
  try {
    // 解析请求体，获取可能的 url 参数
    let url = "https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current"
    
    try {
      const body = await req.json()
      if (body && body.url) {
        url = body.url
      }
    } catch (error) {
      // 请求体解析失败，使用默认 url
    }

    // 检查缓存状态
    if (cachedSig3 && isCacheFresh()) {
      // 缓存新鲜
      if (shouldPreRefresh()) {
        // 快过期了，后台异步刷新
        console.log("🔄 缓存快过期，后台刷新中...")
        refreshSig3InBackground(url)
      }
      
      // 直接返回缓存的 sig3
      console.log("✅ 使用缓存的 sig3")
      return NextResponse.json(
        {
          status: "success",
          __NS_sig3: cachedSig3,
        },
        { status: 200 }
      )
    } else {
      // 缓存过期或不存在，同步刷新
      console.log("🔄 缓存过期，同步刷新中...")
      try {
        const newSig3 = await fetchSig3FromService(url)
        // 更新缓存
        cachedSig3 = newSig3
        lastFetchTime = Date.now()
        
        console.log("✅ 同步刷新 sig3 成功")
        return NextResponse.json(
          {
            status: "success",
            __NS_sig3: newSig3,
          },
          { status: 200 }
        )
      } catch (error: any) {
        // 同步刷新失败
        if (cachedSig3) {
          // 虽然缓存过期，但还有旧值，返回旧值
          console.log("⚠️  同步刷新失败，使用过期缓存")
          return NextResponse.json(
            {
              status: "success",
              __NS_sig3: cachedSig3,
            },
            { status: 200 }
          )
        } else {
          // 完全没有缓存，返回错误
          console.error("❌ 无缓存且刷新失败:", error)
          return NextResponse.json(
            {
              status: "error",
              __NS_sig3: null,
              message: `获取 sigi3 失败: ${error.message || "未知错误"}`,
            },
            { status: 500 }
          )
        }
      }
    }
  } catch (error) {
    console.error("API 接口错误:", error)
    return NextResponse.json(
      {
        status: "error",
        __NS_sig3: null,
        message: "服务器内部错误",
      },
      { status: 500 }
    )
  }
}
