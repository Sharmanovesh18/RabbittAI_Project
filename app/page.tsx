import { UploadForm } from '@/components/upload-form';
import { Zap } from 'lucide-react';

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-background via-background to-secondary/5 py-12 px-4">
      <div className="mx-auto max-w-2xl space-y-8">
        {/* Header */}
        <div className="text-center space-y-3">
          <div className="inline-flex items-center justify-center gap-2 rounded-full bg-primary/10 px-4 py-2 text-sm font-semibold text-primary">
            <Zap className="h-4 w-4" />
            AI-Powered Sales Analytics
          </div>
          
          <h1 className="text-4xl font-bold text-foreground text-balance">
            Sales Insight Automator
          </h1>
          
          <p className="text-lg text-muted-foreground text-balance max-w-xl mx-auto leading-relaxed">
            Upload your sales data and get an instant AI-powered analysis delivered straight to your email.
          </p>
        </div>

        {/* Feature highlights */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-center text-sm">
          <div className="rounded-lg bg-card border border-border p-3">
            <div className="font-semibold text-primary mb-1">Fast Processing</div>
            <div className="text-muted-foreground">Get insights in seconds</div>
          </div>
          <div className="rounded-lg bg-card border border-border p-3">
            <div className="font-semibold text-primary mb-1">AI-Powered</div>
            <div className="text-muted-foreground">Advanced analysis engine</div>
          </div>
          <div className="rounded-lg bg-card border border-border p-3">
            <div className="font-semibold text-primary mb-1">Email Ready</div>
            <div className="text-muted-foreground">Instant delivery to inbox</div>
          </div>
        </div>

        {/* Form Card */}
        <div className="rounded-lg border border-border bg-card shadow-sm p-8">
          <UploadForm />
        </div>

        {/* Footer info */}
        <div className="text-center text-sm text-muted-foreground space-y-2">
          <p>Secure upload • No data storage • One-time processing</p>
          <p className="text-xs">Your data is processed immediately and not retained after analysis</p>
        </div>
      </div>
    </main>
  );
}
