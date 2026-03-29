import { NextRequest, NextResponse } from "next/server"
import { getServerSession } from "next-auth"
import { authOptions } from "@/lib/auth"
import { prisma } from "@/lib/prisma"

export async function GET(req: NextRequest) {
  try {
    const session = await getServerSession(authOptions)

    if (!session?.user?.id) {
      return NextResponse.json(
        { error: "未授权访问" },
        { status: 401 }
      )
    }

    const searchParams = req.nextUrl.searchParams
    const page = parseInt(searchParams.get("page") || "1")
    const limit = parseInt(searchParams.get("limit") || "10")
    const skip = (page - 1) * limit

    const [logs, total] = await Promise.all([
      prisma.apiCallLog.findMany({
        where: { userId: session.user.id },
        orderBy: { createdAt: "desc" },
        skip,
        take: limit,
      }),
      prisma.apiCallLog.count({
        where: { userId: session.user.id },
      }),
    ])

    return NextResponse.json({
      logs,
      pagination: {
        page,
        limit,
        total,
        totalPages: Math.ceil(total / limit),
      },
    })
  } catch (error) {
    console.error("API logs error:", error)
    return NextResponse.json(
      { error: "获取日志失败" },
      { status: 500 }
    )
  }
}

export async function POST(req: NextRequest) {
  try {
    const session = await getServerSession(authOptions)

    if (!session?.user?.id) {
      return NextResponse.json(
        { error: "未授权访问" },
        { status: 401 }
      )
    }

    const body = await req.json()
    const { endpoint, method, statusCode, duration, requestSize, responseSize } = body

    if (!endpoint || !method || !statusCode || !duration) {
      return NextResponse.json(
        { error: "缺少必填字段" },
        { status: 400 }
      )
    }

    const log = await prisma.apiCallLog.create({
      data: {
        userId: session.user.id,
        endpoint,
        method,
        statusCode,
        duration,
        requestSize,
        responseSize,
      },
    })

    return NextResponse.json({ log }, { status: 201 })
  } catch (error) {
    console.error("Create log error:", error)
    return NextResponse.json(
      { error: "创建日志失败" },
      { status: 500 }
    )
  }
}
