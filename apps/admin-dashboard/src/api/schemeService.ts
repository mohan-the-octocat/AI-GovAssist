import type { Scheme } from '../types/scheme';

// Mock Data
let MOCK_SCHEMES: Scheme[] = [
    {
        id: '1',
        name: 'Indira Gandhi National Old Age Pension Scheme (IGNOAPS)',
        category: 'Financial',
        description: 'A monthly pension scheme for senior citizens belonging to the Below Poverty Line (BPL) category.',
        eligibilityCriteria: '60 years or above, BPL household.',
        benefits: 'Rs. 200-500 per month depending on age.',
        officialLink: 'https://nsap.nic.in/',
        status: 'Active',
        lastUpdated: new Date().toISOString()
    },
    {
        id: '2',
        name: 'Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)',
        category: 'Insurance',
        description: 'A one-year renewable life insurance scheme offering coverage for death due to any reason.',
        eligibilityCriteria: '18-50 years, having a bank account.',
        benefits: 'Life cover of Rs. 2 Lakhs.',
        officialLink: 'https://financialservices.gov.in/',
        status: 'Active',
        lastUpdated: new Date().toISOString()
    }
];

export const schemeService = {
    getSchemes: async (): Promise<Scheme[]> => {
        // Simulate API delay
        await new Promise(resolve => setTimeout(resolve, 500));
        return [...MOCK_SCHEMES];
    },

    createScheme: async (scheme: Omit<Scheme, 'id' | 'lastUpdated'>): Promise<Scheme> => {
        await new Promise(resolve => setTimeout(resolve, 500));
        const newScheme: Scheme = {
            ...scheme,
            id: Math.random().toString(36).substr(2, 9),
            lastUpdated: new Date().toISOString()
        };
        MOCK_SCHEMES.push(newScheme);
        return newScheme;
    },

    deleteScheme: async (id: string): Promise<void> => {
        await new Promise(resolve => setTimeout(resolve, 500));
        MOCK_SCHEMES = MOCK_SCHEMES.filter(s => s.id !== id);
    }
};
