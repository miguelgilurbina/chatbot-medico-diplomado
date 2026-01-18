import { format } from 'date-fns';
import { SourceReference } from '@/lib/api';

interface MessageBubbleProps {
  message: string;
  isUser: boolean;
  timestamp: Date;
  sources?: SourceReference[];
}

export default function MessageBubble({ message, isUser, timestamp, sources }: MessageBubbleProps) {
  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-4`}>
      <div className={`max-w-[70%] ${isUser ? 'order-2' : 'order-1'}`}>
        <div
          className={`rounded-2xl px-4 py-3 ${
            isUser
              ? 'bg-primary-600 text-white'
              : 'bg-gray-100 text-gray-900 border border-gray-200'
          }`}
        >
          <div className="whitespace-pre-wrap break-words">{message}</div>

          {sources && sources.length > 0 && (
            <div className="mt-3 pt-3 border-t border-gray-300/30">
              <p className="text-xs font-semibold mb-2 opacity-75">Fuentes:</p>
              <div className="space-y-1">
                {sources.map((source, idx) => (
                  <div key={idx} className="text-xs opacity-75">
                    <span className="font-medium">{source.type}:</span> {source.content}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <div className={`text-xs text-gray-500 mt-1 ${isUser ? 'text-right' : 'text-left'}`}>
          {format(timestamp, 'HH:mm')}
        </div>
      </div>
    </div>
  );
}
