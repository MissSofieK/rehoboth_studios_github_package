import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { BarChart3, TrendingUp, DollarSign, PieChart, FileText, Moon, Sun } from "lucide-react";
import { APP_TITLE } from "@/const";
import { Link } from "wouter";
import { useTheme } from "@/contexts/ThemeContext";

export default function Home() {
  const { theme, toggleTheme } = useTheme();

  const features = [
    {
      title: "Overview",
      description: "Key metrics and scenario comparison at a glance",
      icon: BarChart3,
      href: "/overview",
      color: "text-blue-500"
    },
    {
      title: "Revenue Analysis",
      description: "Revenue projections by service and scenario",
      icon: TrendingUp,
      href: "/revenue",
      color: "text-green-500"
    },
    {
      title: "Expense Breakdown",
      description: "Detailed cost analysis and expense tracking",
      icon: DollarSign,
      href: "/expenses",
      color: "text-orange-500"
    },
    {
      title: "Profitability",
      description: "P&L statements, EBITDA, and ROI analysis",
      icon: PieChart,
      href: "/profitability",
      color: "text-purple-500"
    },
    {
      title: "Balance Sheet",
      description: "Assets, liabilities, and equity projections",
      icon: FileText,
      href: "/balance-sheet",
      color: "text-cyan-500"
    },
    {
      title: "Documentation",
      description: "Business case, risk analysis, and methodology",
      icon: FileText,
      href: "/documentation",
      color: "text-pink-500"
    }
  ];

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card">
        <div className="container mx-auto px-4 py-6 flex justify-between items-center">
          <div>
            <h1 className="text-3xl font-bold text-foreground">{APP_TITLE}</h1>
            <p className="text-sm text-muted-foreground mt-1">Financial Analysis & Business Case Dashboard</p>
          </div>
          <Button
            variant="outline"
            size="icon"
            onClick={toggleTheme}
            className="rounded-full"
          >
            {theme === 'dark' ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
          </Button>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-16 text-center">
        <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-4">
          Rehoboth Studios
        </h2>
        <p className="text-xl text-muted-foreground mb-8 max-w-2xl mx-auto">
          Comprehensive financial projections and business analysis for a scaled-down recording studio operation in Prague, Czech Republic
        </p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link href="/overview">
            <Button size="lg" className="gap-2">
              <BarChart3 className="h-5 w-5" />
              View Dashboard
            </Button>
          </Link>
          <Link href="/documentation">
            <Button size="lg" variant="outline" className="gap-2">
              <FileText className="h-5 w-5" />
              Read Documentation
            </Button>
          </Link>
        </div>
      </section>

      {/* Key Highlights */}
      <section className="container mx-auto px-4 py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
          <Card className="bg-card border-border">
            <CardHeader>
              <CardTitle className="text-2xl">691,500 CZK</CardTitle>
              <CardDescription>Initial Investment</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                82% reduction from original business case (3.9M CZK)
              </p>
            </CardContent>
          </Card>
          <Card className="bg-card border-border">
            <CardHeader>
              <CardTitle className="text-2xl">60.8%</CardTitle>
              <CardDescription>Breakeven Utilization</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                Studio utilization required to cover all operating costs
              </p>
            </CardContent>
          </Card>
          <Card className="bg-card border-border">
            <CardHeader>
              <CardTitle className="text-2xl">3-5 Years</CardTitle>
              <CardDescription>Payback Period</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                Depending on scenario (Optimistic: 3 years, Realistic: 5 years)
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Features Grid */}
        <h3 className="text-2xl font-bold text-foreground mb-6">Explore the Dashboard</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature) => {
            const Icon = feature.icon;
            return (
              <Link key={feature.title} href={feature.href}>
                <Card className="bg-card border-border hover:border-primary transition-colors cursor-pointer h-full">
                  <CardHeader>
                    <div className="flex items-center gap-3 mb-2">
                      <div className={`p-2 rounded-lg bg-background ${feature.color}`}>
                        <Icon className="h-6 w-6" />
                      </div>
                      <CardTitle className="text-foreground">{feature.title}</CardTitle>
                    </div>
                    <CardDescription className="text-muted-foreground">
                      {feature.description}
                    </CardDescription>
                  </CardHeader>
                </Card>
              </Link>
            );
          })}
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-border bg-card mt-16">
        <div className="container mx-auto px-4 py-8 text-center text-sm text-muted-foreground">
          <p>© 2025 Rehoboth Studios. All rights reserved.</p>
          <p className="mt-2">Financial projections based on market research and conservative assumptions.</p>
        </div>
      </footer>
    </div>
  );
}
