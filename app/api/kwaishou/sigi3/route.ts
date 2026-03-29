import { NextRequest, NextResponse } from "next/server"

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

    // 构建请求参数
    const requestData = {
      url: url
    }

    try {
      // 使用 AbortController 实现 10 秒超时
      const controller = new AbortController()
      const timeoutId = setTimeout(() => controller.abort(), 10000) // 10秒超时
      
      try {
        // 直接请求本地 FastAPI 服务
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

        // 检查响应状态
        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}))
          return NextResponse.json(
            {
              status: "error",
              __NS_sig3: null,
              message: errorData.detail || `FastAPI 服务返回错误: ${response.status}`,
            },
            { status: response.status }
          )
        }

        // 解析响应数据
        const data = await response.json()

        if (data.status === "success") {
          return NextResponse.json(
            {
              status: "success",
              __NS_sig3: data.__NS_sig3,
            },
            { status: 200 }
          )
        } else {
          return NextResponse.json(
            {
              status: "error",
              __NS_sig3: null,
              message: data.message || "获取 sigi3 失败",
            },
            { status: 500 }
          )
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
    } catch (fetchError: any) {
      if (fetchError.message === "请求超时") {
        return NextResponse.json(
          {
            status: "error",
            __NS_sig3: null,
            message: "请求超时，请检查 FastAPI 服务是否运行",
          },
          { status: 504 }
        )
      } else if (fetchError.message.includes("connect ECONNREFUSED")) {
        return NextResponse.json(
          {
            status: "error",
            __NS_sig3: null,
            message: "FastAPI 服务未启动，请先运行: uvicorn sig3_service:app --host 0.0.0.0 --port 8000",
          },
          { status: 503 }
        )
      }

      console.error("请求 FastAPI 服务失败:", fetchError)
      return NextResponse.json(
        {
          status: "error",
          __NS_sig3: null,
          message: `获取 sigi3 失败: ${fetchError.message || "未知错误"}`,
        },
        { status: 500 }
      )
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
