import React, { useCallback, useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

const OPEN_DELAY_MS = 450;
const CLOSE_DELAY_MS = 180;
const POPOVER_WIDTH = 420;
const POPOVER_MAX_HEIGHT = 380;

/** Conta as linhas de um conteúdo markdown (0 quando vazio). */
export const countLines = (content) => (content ? String(content).split(/\r\n|\r|\n/).length : 0);

const computePosition = (rect) => {
    const margin = 12;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const width = Math.min(POPOVER_WIDTH, vw - margin * 2);
    const spaceRight = vw - rect.right - margin;
    let left = spaceRight >= width ? rect.right + margin : rect.left - width - margin;
    left = Math.max(margin, Math.min(left, vw - width - margin));
    const top = Math.max(margin, Math.min(rect.top, vh - POPOVER_MAX_HEIGHT - margin));
    return { top, left, width };
};

/**
 * Envolve um card e mostra, ao passar o mouse, um modal de preview
 * com o markdown renderizado e rolagem própria.
 */
const CardHoverPreview = ({ title, content, children }) => {
    const anchorRef = useRef(null);
    const openTimer = useRef(null);
    const closeTimer = useRef(null);
    const [position, setPosition] = useState(null);

    const clearTimers = () => {
        clearTimeout(openTimer.current);
        clearTimeout(closeTimer.current);
    };

    const scheduleOpen = useCallback(() => {
        if (!content || !content.trim()) return;
        clearTimers();
        openTimer.current = setTimeout(() => {
            if (anchorRef.current) setPosition(computePosition(anchorRef.current.getBoundingClientRect()));
        }, OPEN_DELAY_MS);
    }, [content]);

    const scheduleClose = useCallback(() => {
        clearTimers();
        closeTimer.current = setTimeout(() => setPosition(null), CLOSE_DELAY_MS);
    }, []);

    const keepOpen = useCallback(() => clearTimeout(closeTimer.current), []);

    useEffect(() => clearTimers, []);

    return (
        <div ref={anchorRef} onMouseEnter={scheduleOpen} onMouseLeave={scheduleClose} onDragStart={() => { clearTimers(); setPosition(null); }}>
            {children}
            {position && typeof document !== 'undefined' && createPortal(
                <div
                    role="dialog"
                    aria-label={`Preview: ${title}`}
                    onMouseEnter={keepOpen}
                    onMouseLeave={scheduleClose}
                    style={{ position: 'fixed', top: position.top, left: position.left, width: position.width, maxHeight: POPOVER_MAX_HEIGHT, zIndex: 60 }}
                    className="flex flex-col overflow-hidden rounded-xl border border-gray-300 bg-white shadow-2xl dark:border-gray-600 dark:bg-gray-900"
                >
                    <div className="border-b border-gray-200 px-4 py-2 text-sm font-bold text-gray-900 dark:border-gray-700 dark:text-gray-100">
                        {title}
                    </div>
                    <div className="prose prose-sm max-w-none overflow-y-auto px-4 py-3 text-sm text-gray-800 dark:prose-invert dark:text-gray-200">
                        <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
                    </div>
                </div>,
                document.body
            )}
        </div>
    );
};

export default CardHoverPreview;
