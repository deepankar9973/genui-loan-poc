// src/components/ui/expense-summary/ExpenseSummary.tsx
"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";

interface ExpenseCategory {
  category: string;
  amount: number;
  percentage: number;
}

interface ExpenseSummaryProps {
  data: ExpenseCategory[];
  total: number;
}

export const ExpenseSummary = ({ data, total }: ExpenseSummaryProps) => {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Expense Summary</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          {data.map((item, index) => (
            <div key={index} className="space-y-2">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <span className="font-medium">{item.category}</span>
                  <span className="text-sm text-muted-foreground">
                    ₹{item.amount.toLocaleString()}
                  </span>
                </div>
                <span className="text-sm font-medium">{item.percentage.toFixed(1)}%</span>
              </div>
              <Progress value={item.percentage} />
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
};