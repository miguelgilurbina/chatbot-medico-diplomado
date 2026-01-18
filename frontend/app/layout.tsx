import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'ChatBot Médico - Asistente Virtual',
  description: 'Consulta información sobre farmacias de turno y medicamentos en Chile',
  keywords: ['chatbot', 'médico', 'farmacias', 'medicamentos', 'Chile', 'MINSAL'],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="es">
      <body className="antialiased">{children}</body>
    </html>
  );
}
