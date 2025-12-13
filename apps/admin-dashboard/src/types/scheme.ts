export type SchemeCategory = 'Health' | 'Financial' | 'Pension' | 'Insurance' | 'Mobility';
export type SchemeStatus = 'Active' | 'Inactive' | 'PhasedOut';

export interface Scheme {
    id: string;
    name: string;
    category: SchemeCategory;
    description: string;
    eligibilityCriteria: string;
    benefits: string;
    officialLink: string;
    status: SchemeStatus;
    lastUpdated: string;
}
