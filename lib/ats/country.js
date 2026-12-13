/**
 * The one country this index is for. Boards that search or filter by country
 * (Workday's facet, SuccessFactors', Phenom's, Radancy's, Eightfold's and
 * Oracle's location search, iCIMS', Jobvite's and Avature's keyword) ask for
 * this one, and a place they write without its country is placed here.
 */
export const COUNTRY = {
    /** The name boards search for and the one written after a bare city. */
    name: "France",
    code: "FR",
    alpha3: "FRA",
    /** GeoNames id, Radancy's country facet. */
    geoname: "3017382",
    /** Taleo's and SuccessFactors' language for the local postings. */
    lang: "fr",
    locale: "fr_FR",
    /** The country as boards spell it in a facet or a field. */
    names: /^(?:france|fr|fra|frankreich|francia)$/i,
    /** The country named anywhere in a place. */
    named: /\b(?:france|frankreich|francia|FR|FRA)\b/i,
};
export const inCountry = (label) => [label, COUNTRY.name].filter(Boolean).join(", ");
