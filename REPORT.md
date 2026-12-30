# Postfiatd autobridging math

Pin 0085a1ff885d6a446369cf73a4430f75af22be55. Synthetic model only, does not execute postfiatd.

Claims:
1. Autobridge config: src/xrpld/app/tx/detail/CreateOffer.cpp:64-70 offersAutobridge feature gate; :77-87 createBook autobridge param; src/xrpld/app/paths/BookListeners.h:58-63 book with autobridge book pair.
2. Bridge step selection: src/xrpld/app/paths/detail/BookStep.cpp:1136-1148 chooses best of bridged/direct streams, bridge book stream only when autobridge enabled.
3. Quality composition model: bridged rate = leg1 rate * leg2 rate (exact Fraction), compare to direct.
4. Partial fill model: fill=min(want,available legs), remainder=want-fill.
5. Unfunded model: funded=min(balance,offered), zero-funded offers skipped.
Limits: no live orderbook, transfer rates/quality rounding approximated, AMM interaction out of scope.
