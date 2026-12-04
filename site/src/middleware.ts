import { defineMiddleware } from 'astro:middleware';
import { renderUiHtml } from './lib/presentation.mjs';

export const onRequest = defineMiddleware(async (context, next) => {
  const response = await next();
  if (!response.headers.get('content-type')?.includes('text/html')) return response;
  return new Response(renderUiHtml(await response.text(), context.url.pathname), {
    status: response.status, headers: response.headers,
  });
});
