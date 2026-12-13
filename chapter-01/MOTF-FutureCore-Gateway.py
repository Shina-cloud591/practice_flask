
import time
from flask import Flask, request, make_response, redirect, abort, g
app = Flask(__name__)
@app.before_request
def audit_future_ingress():
    g.start_time=time.time()
    header_var=request.headers.get("X-Visitor-Tier")
    if header_var is None:
        header_var=request.headers.get("X-Visitor-Tier" , "STANDARD-TICKET")
    g.session_id= f"MOTF-{int(time.time() * 1000)}"
    print(f"\n\n\n[FUTURE IN] Session:{g.session_id} | Tier: {header_var} |Path: {request.path}")

@app.after_request
def seal_future_egress(response):
    processing_time=time.time() - g.start_time
    response.headers["X-MOTF-System"]="FUTURE-CORE-v3"
    response.headers["X-Session-ID"]=g.session_id
    response.headers["X-Processing-Time"]=f"{processing_time:.4f}s"
    print(f"\n\n\n[FUTURE OUT] Status:{response.status_code} | Session: {g.session_id} | Time: {processing_time:.4f}s")
    return response
@app.route("/api/v1/pod/experience/<int:pod_id>")
def activate_neural_pod(pod_id):
    if pod_id <=0 or pod_id >100:
        abort(404)
    elif pod_id == 42:
        abort(503)
    else:
        text1=f"Neural Pod #{pod_id} activated for Session: {g.session_id}"
        res1=make_response(text1 , 200)
        return res1 
@app.route("/api/v1/biometric/access")
def verify_biometric_pass():
    cookie_var=request.cookies.get("future_pass")
    if cookie_var is None:
        text2="Biometric scan incomplete. Issuing guest temporal pass."
        res2=make_response(text2 , 201)
        res2.set_cookie("future_pass" , "MOTF-VIP-QUANTUM-77" )
        print("\n\n\n[BIOMETRIC GATE] New VIP temporal pass set in cookie.")
        return res2
    else:
        text3=f"Biometric access granted! Active pass:{cookie_var}"
        res3=make_response(text3 , 200)
        return res3

@app.route("/legacy/exhibit-entry")
def redirect_legacy_exhibit():
    print("\n\n\n[LEGACY REROUTE] Diverting legacy entry to Pod 10...")
    return redirect("/api/v1/pod/experience/10" , 301)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
