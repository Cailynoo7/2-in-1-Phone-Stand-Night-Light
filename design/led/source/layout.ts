export const board = { width: 28, height: 22 };
export const mounting = [[-11,0],[11,0]] as const;
export function rotationForOpening(native: string, target: string) { const a:Record<string,number>={right:0,up:90,left:180,down:270}; return (a[target]-a[native]+360)%360; }
