'use client';

import { Mail } from 'lucide-react';
import { Input } from '@/components/ui/input';

interface EmailInputProps {
  value: string;
  onChange: (value: string) => void;
  error?: string;
  disabled?: boolean;
}

export function EmailInput({ value, onChange, error, disabled = false }: EmailInputProps) {
  return (
    <div className="space-y-2">
      <label htmlFor="email" className="block text-sm font-semibold text-foreground">
        Recipient Email Address
      </label>
      
      <div className="relative">
        <Mail className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground pointer-events-none" />
        <Input
          id="email"
          type="email"
          placeholder="your.email@company.com"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          disabled={disabled}
          className="pl-10"
          aria-invalid={!!error}
          aria-describedby={error ? 'email-error' : undefined}
        />
      </div>

      {error && (
        <p id="email-error" className="text-xs text-destructive font-medium">
          {error}
        </p>
      )}
    </div>
  );
}
