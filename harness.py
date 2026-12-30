"""Stdlib synthetic autobridging model. Does not execute postfiatd.
Pin 0085a1ff885d6a446369cf73a4430f75af22be55. Rates are Fraction out/in."""
import hashlib
from fractions import Fraction
def bridged_rate(r1,r2): return r1*r2
def better(direct,bridged): return 'bridged' if bridged>direct else ('direct' if direct>bridged else 'equal')
def fill(want,available): return min(want,available)
def remainder(want,available): return want-fill(want,available)
def output(amount,rate): return Fraction(amount)*rate
def funded(balance,offered): return min(balance,offered)
def skip_unfunded(offers): return [o for o in offers if o[1]>0]
CASES=[]
def case(c,g,w): CASES.append((c,g,w))
case('bridged_rate_product',bridged_rate(Fraction(2),Fraction(3)),Fraction(6))
case('bridged_rate_fraction',bridged_rate(Fraction(1,2),Fraction(1,2)),Fraction(1,4))
case('bridged_rate_identity',bridged_rate(Fraction(5),Fraction(1)),Fraction(5))
case('better_bridged',better(Fraction(2),Fraction(3)),'bridged')
case('better_direct',better(Fraction(3),Fraction(2)),'direct')
case('better_equal',better(Fraction(2),Fraction(2)),'equal')
case('fill_full',fill(100,150),100)
case('fill_partial',fill(100,60),60)
case('fill_zero_available',fill(100,0),0)
case('remainder_partial',remainder(100,60),40)
case('remainder_full',remainder(100,150),0)
case('output_bridged',output(10,bridged_rate(Fraction(2),Fraction(3))),Fraction(60))
case('output_fraction',output(3,Fraction(1,2)),Fraction(3,2))
case('funded_capped',funded(40,100),40)
case('funded_full',funded(200,100),100)
case('funded_zero',funded(0,100),0)
case('skip_unfunded',skip_unfunded([('a',10),('b',0),('c',5)]),[('a',10),('c',5)])
case('skip_all_unfunded',skip_unfunded([('a',0)]),[])
case('two_leg_inverse',bridged_rate(Fraction(2),Fraction(1,2)),Fraction(1))
case('bridged_vs_direct_output',output(10,Fraction(6))>output(10,Fraction(5)),True)
case('partial_two_leg_limit',fill(100,min(80,60)),60)
case('remainder_two_leg',remainder(100,min(80,60)),40)
case('rate_order_commutes',bridged_rate(Fraction(2,3),Fraction(3,4)),bridged_rate(Fraction(3,4),Fraction(2,3)))
case('output_zero_amount',output(0,Fraction(5)),Fraction(0))
def main():
 lines=[];p=0
 for c,g,w in CASES:
  ok=g==w;p+=ok;lines.append('%s %s got=%r want=%r'%('PASS' if ok else 'FAIL',c,g,w))
 for l in lines: print(l)
 print('cases=%d passed=%d failed=%d'%(len(CASES),p,len(CASES)-p))
 print('results_sha256='+hashlib.sha256(('\n'.join(lines)+'\n').encode()).hexdigest())
 print('HARNESS OK' if p==len(CASES) else 'HARNESS FAIL')
 if p!=len(CASES): raise SystemExit(1)
if __name__=='__main__': main()
