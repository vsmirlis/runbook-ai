export function RiskBadge({risk}:{risk:string}){return <span className={`risk ${risk}`}><i/>{risk.replace('_',' ')}</span>}
