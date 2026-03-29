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
    const days = parseInt(searchParams.get("days") || "30")

    const startDate = new Date()
    startDate.setDate(startDate.getDate() - days)

    const stats = await prisma.apiCallLog.groupBy({
      by: ["statusCode"],
      where: {
        userId: session.user.id,
        createdAt: {
          gte: startDate,
        },
      },
      _count: {
        statusCode: true,
      },
      _avg: {
        duration: true,
      },
    })

    const totalCalls = stats.reduce((sum, stat) => sum + stat._count.statusCode, 0)
    const avgDuration = stats.reduce((sum, stat) => sum + (stat._avg.duration || 0), 0) / stats.length || 0

    const dailyStats = await prisma.$queryRaw<Array<{ date: string; count: bigint }>>`
      SELECT 
        DATE("createdAt") as date,
        COUNT(*) as count
      FROM "ApiCallLog"
      WHERE 
        "userId" = ${session.user.id}
        AND "createdAt" >= ${startDate}
      GROUP BY DATE("createdAt")
      ORDER BY date ASC
    `

    return NextResponse.json({
      summary: {
        totalCalls,
        avgDuration: Math.round(avgDuration),
        successRate: stats.find(s => s.statusCode >= 200 && s.statusCode < 300)?._count.statusCode || 0 / totalCalls * 100 || 0,
      },
      byStatus: stats.map(stat => ({
        statusCode: stat.statusCode,
        count: stat._count.statusCode,
        avgDuration: Math.round(stat._avg.duration || 0),
      })),
      daily: dailyStats.map(stat => ({
        date: stat.date,
        count: Number(stat.count),
      })),
    })
  } catch (error) {
    console.error("Stats error:", error)
    return NextResponse.json(
      { error: "获取统计数据失败" },
      { status: 500 }
    )
  }
}
