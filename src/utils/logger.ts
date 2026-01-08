export const logger = {
    info: (msg: string, data?: any) => {
        console.log(`[INFO] ${msg}`, data ? JSON.stringify(data, null, 2) : '');
    },
    error: (msg: string, err?: any) => {
        console.error(`[ERROR] ${msg}`, err);
    },
    warn: (msg: string, data?: any) => {
        console.warn(`[WARN] ${msg}`, data ? JSON.stringify(data, null, 2) : '');
    },
};
