"""Sample-domain signal summaries; no speech recognition or loudness claims."""
import numpy as np
from pcm_sample_processor import CFG,valid,db,peak

def analyze(x,rate):
    valid(x); n=len(x); ch=x.shape[1]; p=peak(x); rms=float(np.sqrt(np.mean(x*x))); threshold=10**(CFG['silence_threshold_dbfs']/20)
    win=max(1,rate*CFG['silence_window_ms']//1000); minimum=(rate*CFG['minimum_silence_ms']+999)//1000
    ranges=[]; start=None
    for a in range(0,n,win):
        b=min(a+win,n); quiet=peak(x[a:b])<=threshold
        if quiet and start is None:start=a
        if not quiet and start is not None:
            if a-start>=minimum:ranges.append([start,a])
            start=None
    if start is not None and n-start>=minimum:ranges.append([start,n])
    bins=[]; count=min(CFG['max_waveform_bins'],n)
    for i in range(count):
        a=i*n//count;b=(i+1)*n//count; seg=x[a:b]; bins.append({'start_sample':a,'end_sample_exclusive':b,'min':float(seg.min()),'max':float(seg.max())})
    return {'sample_rate':rate,'channels':ch,'sample_frames':n,'duration_seconds':n/rate,'sample_peak_dbfs':db(p),'rms_dbfs':db(rms),'dc_offset_per_channel':x.mean(axis=0).tolist(),'full_scale_sample_values':int(np.count_nonzero(np.abs(x)>=1.0)),'silence_detection':{'threshold_dbfs':CFG['silence_threshold_dbfs'],'window_samples':win,'minimum_samples':minimum,'intervals_half_open':ranges,'basis':'all channels peak <= threshold; window-aligned, not word boundaries'},'waveform_bins':bins,'true_peak':'NOT_RUN','integrated_loudness':'NOT_RUN'}
