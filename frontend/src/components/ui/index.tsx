import React from 'react';
import type { InputHTMLAttributes, ButtonHTMLAttributes } from 'react';
import styles from './ui.module.css';

// --- Button ---
interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'danger';
  icon?: React.ReactNode;
}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ children, variant = 'primary', className = '', icon, ...props }, ref) => {
    const variantClass = {
      primary: styles.buttonPrimary,
      secondary: styles.buttonSecondary,
      danger: styles.buttonDanger,
    }[variant];

    return (
      <button 
        ref={ref}
        className={`${styles.button} ${variantClass} ${className}`} 
        {...props}
      >
        {icon && <span className={styles.buttonIcon}>{icon}</span>}
        {children}
      </button>
    );
  }
);
Button.displayName = 'Button';

// --- Card ---
export function Card({ children, className = '', style }: { children: React.ReactNode, className?: string, style?: React.CSSProperties }) {
  return <div className={`${styles.card} ${className}`} style={style}>{children}</div>;
}

export function CardHeader({ title, action, className = '', style }: { title: string, action?: React.ReactNode, className?: string, style?: React.CSSProperties }) {
  return (
    <div className={`${styles.cardHeader} ${className}`} style={style}>
      <h3 className={styles.cardTitle}>{title}</h3>
      {action && <div>{action}</div>}
    </div>
  );
}

export function CardBody({ children, className = '', style }: { children: React.ReactNode, className?: string, style?: React.CSSProperties }) {
  return <div className={`${styles.cardBody} ${className}`} style={style}>{children}</div>;
}

export function CardFooter({ children, className = '', style }: { children: React.ReactNode, className?: string, style?: React.CSSProperties }) {
  return <div className={`${styles.cardFooter} ${className}`} style={style}>{children}</div>;
}

// --- Input ---
interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label: string;
}

export const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ label, className = '', id, ...props }, ref) => {
    const inputId = id || label.replace(/\s+/g, '-').toLowerCase();
    
    return (
      <div className={`${styles.inputGroup} ${className}`}>
        <label htmlFor={inputId} className={styles.inputLabel}>{label}</label>
        <input
          id={inputId}
          ref={ref}
          className={styles.inputField}
          {...props}
        />
      </div>
    );
  }
);
Input.displayName = 'Input';

// --- Table ---
export function TableContainer({ children, className = '' }: { children: React.ReactNode, className?: string }) {
  return <div className={`${styles.tableContainer} ${className}`}>{children}</div>;
}

export function Table({ children }: { children: React.ReactNode }) {
  return <table className={styles.table}>{children}</table>;
}

export function Badge({ status, children }: { status: 'active' | 'inactive' | 'pending' | string, children?: React.ReactNode }) {
  const getBadgeClass = (s: string) => {
    if (s.toLowerCase() === 'active' || s.toLowerCase() === 'completed') return styles.badgeActive;
    if (s.toLowerCase() === 'inactive' || s.toLowerCase() === 'overdue' || s.toLowerCase() === 'critical') return styles.badgeDanger || styles.badgeInactive;
    return styles.badgePending;
  };
  
  return <span className={`${styles.badge} ${getBadgeClass(status)}`}>{children || status}</span>;
}
