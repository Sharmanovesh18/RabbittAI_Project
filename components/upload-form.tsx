'use client';

import { useState } from 'react';
import { AlertCircle, CheckCircle, Loader2, FileText } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { FileUpload } from './file-upload';
import { EmailInput } from './email-input';
import { uploadSalesFile, validateFile, validateEmail } from '@/lib/api-client';

type Status = 'idle' | 'uploading' | 'success' | 'error';

interface FormError {
  file?: string;
  email?: string;
  submit?: string;
}

export function UploadForm() {
  const [file, setFile] = useState<File | null>(null);
  const [email, setEmail] = useState('');
  const [status, setStatus] = useState<Status>('idle');
  const [summary, setSummary] = useState<string>('');
  const [errors, setErrors] = useState<FormError>({});

  const handleFileSelect = (selectedFile: File | null) => {
    setFile(selectedFile);
    setErrors((prev) => ({ ...prev, file: undefined }));
  };

  const handleEmailChange = (value: string) => {
    setEmail(value);
    setErrors((prev) => ({ ...prev, email: undefined }));
  };

  const validateForm = (): boolean => {
    const newErrors: FormError = {};

    if (!file) {
      newErrors.file = 'Please select a file to upload';
    } else {
      const fileValidation = validateFile(file);
      if (!fileValidation.valid) {
        newErrors.file = fileValidation.error;
      }
    }

    if (!email) {
      newErrors.email = 'Email address is required';
    } else {
      const emailValidation = validateEmail(email);
      if (!emailValidation.valid) {
        newErrors.email = emailValidation.error;
      }
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    setStatus('uploading');
    setSummary('');
    setErrors({});

    try {
      const response = await uploadSalesFile(file!, email);

      if (response.success) {
        setStatus('success');
        setSummary(response.summary || '');
        setFile(null);
        setEmail('');
      } else {
        setStatus('error');
        setErrors({ submit: response.error || 'Upload failed. Please try again.' });
      }
    } catch (error) {
      setStatus('error');
      setErrors({
        submit: error instanceof Error ? error.message : 'An unexpected error occurred',
      });
    }
  };

  const isLoading = status === 'uploading';

  return (
    <div className="w-full max-w-2xl space-y-6">
      <form onSubmit={handleSubmit} className="space-y-6">
        <FileUpload
          onFileSelect={handleFileSelect}
          selectedFile={file}
          disabled={isLoading}
        />

        {errors.file && (
          <Alert variant="destructive" className="border-destructive/50 bg-destructive/10">
            <AlertCircle className="h-4 w-4" />
            <AlertDescription>{errors.file}</AlertDescription>
          </Alert>
        )}

        <EmailInput
          value={email}
          onChange={handleEmailChange}
          error={errors.email}
          disabled={isLoading}
        />

        <Button
          type="submit"
          disabled={isLoading}
          size="lg"
          className="w-full bg-primary hover:bg-primary/90 text-primary-foreground"
        >
          {isLoading ? (
            <>
              <Loader2 className="mr-2 h-4 w-4 animate-spin" />
              Processing Your File...
            </>
          ) : (
            <>
              <FileText className="mr-2 h-4 w-4" />
              Analyze & Send Summary
            </>
          )}
        </Button>
      </form>

      {errors.submit && (
        <Alert variant="destructive" className="border-destructive/50 bg-destructive/10">
          <AlertCircle className="h-4 w-4" />
          <AlertDescription>{errors.submit}</AlertDescription>
        </Alert>
      )}

      {status === 'success' && (
        <Alert className="border-green-200 bg-green-50">
          <CheckCircle className="h-4 w-4 text-green-600" />
          <AlertDescription className="text-green-800">
            Success! Your sales analysis has been generated and sent to {email}. Check your inbox for the detailed summary.
          </AlertDescription>
        </Alert>
      )}

      {summary && (
        <div className="rounded-lg border border-border bg-card p-6 space-y-3">
          <h3 className="font-semibold text-foreground flex items-center gap-2">
            <FileText className="h-4 w-4 text-primary" />
            AI-Generated Summary Preview
          </h3>
          <p className="text-sm text-foreground leading-relaxed whitespace-pre-wrap">
            {summary}
          </p>
        </div>
      )}

      <div className="rounded-lg bg-muted/30 p-4 text-sm text-muted-foreground space-y-2">
        <p className="font-medium text-foreground">Supported Formats:</p>
        <ul className="list-disc list-inside space-y-1">
          <li>CSV (.csv) - Comma-separated values</li>
          <li>Excel (.xlsx, .xls) - Microsoft Excel spreadsheets</li>
          <li>Maximum file size: 10 MB</li>
        </ul>
      </div>
    </div>
  );
}
