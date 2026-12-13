// /fr/entreprises/<slug>/ and /en/companies/<slug>/ when no page is there (the
// rewrites in vercel.json, which run after the files): a company under
// company_pages.py's minimum of postings, or one that left the index. Sent to
// the home page. A redirect in vercel.json would run before the files and take
// the pages that exist too.
export default {
  fetch(request) {
    const lang = new URL(request.url).searchParams.get("lang") === "en" ? "en" : "fr";
    return new Response(null, { status: 302, headers: { Location: `/${lang}/` } });
  },
};
