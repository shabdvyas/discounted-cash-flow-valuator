# Discounted Cash Flow Valuator
def dcf(fcf0,growth,years,discount,terminal_growth,shares=1,net_debt=0):
    pv=0;fcf=fcf0;projected=[]
    for t in range(1,years+1):
        fcf=fcf0*(1+growth)**t;projected.append(fcf);pv+=fcf/(1+discount)**t
    terminal=fcf*(1+terminal_growth)/(discount-terminal_growth)
    pv_terminal=terminal/(1+discount)**years
    enterprise=pv+pv_terminal;equity=enterprise-net_debt
    return {"projected_fcf":projected,"pv_fcf":pv,"terminal_value":terminal,
            "pv_terminal":pv_terminal,"enterprise_value":enterprise,
            "equity_value":equity,"per_share":equity/shares}
if __name__=="__main__":
    r=dcf(100,0.12,5,0.11,0.04,shares=50,net_debt=120)
    print("Projected FCF (crore):",[round(x,1) for x in r["projected_fcf"]])
    print(f"PV of FCF: {r['pv_fcf']:.1f}  PV of terminal: {r['pv_terminal']:.1f}")
    print(f"Enterprise value: {r['enterprise_value']:.1f} crore")
    print(f"Equity value: {r['equity_value']:.1f} crore  Per share: Rs {r['per_share']:.2f}")
    print("\nSensitivity (per share):")
    for disc in (0.09,0.11,0.13):
        row=[dcf(100,g,5,disc,0.04,50,120)["per_share"] for g in (0.08,0.12,0.16)]
        print(f"discount {disc:.0%}:",[round(x,2) for x in row])
