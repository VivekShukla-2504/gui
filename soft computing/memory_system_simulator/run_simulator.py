from collections import OrderedDict, defaultdict, deque
if self.replacement == 'LRU':
self.map.move_to_end(vpn)
return
if len(self.map) >= self.entries:
self.map.popitem(last=False)
self.map[vpn] = frame


def reset(self):
self.map = OrderedDict()
self.stats = defaultdict(int)


def get_stats(self):
return dict(self.stats)


# ----------------- Simulator Runner -----------------
class MemorySystemSimulator:
def __init__(self, cache_cfg=None, paging_cfg=None, tlb_cfg=None):
cache_cfg = cache_cfg or {}
paging_cfg = paging_cfg or {}
tlb_cfg = tlb_cfg or {}
self.cache = Cache(**cache_cfg)
self.paging = PagingSystem(**paging_cfg)
self.tlb = TLB(**tlb_cfg)
self.timeline = [] # record per-access events


def reset(self):
self.cache.reset()
self.paging.reset()
self.tlb.reset()
self.timeline = []


def run_trace(self, trace_list):
for addr in trace_list:
# translate
vpn = addr // self.paging.page_size
tlb_frame, tlb_hit = self.tlb.lookup(vpn)
page_fault = False
if not tlb_hit:
frame, offset, page_fault = self.paging.translate(addr)
self.tlb.insert(vpn, frame)
else:
frame = tlb_frame
offset = addr % self.paging.page_size


phys_addr = frame * self.paging.page_size + offset
cache_hit = self.cache.access(phys_addr)


self.timeline.append({
'va': addr,
'vpn': vpn,
'frame': frame,
'tlb_hit': tlb_hit,
'page_fault': page_fault,
'phys_addr': phys_addr,
'cache_hit': cache_hit
})


def get_aggregate_stats(self):
cache_stats = self.cache.get_stats()
paging_stats = self.paging.get_stats()
tlb_stats = self.tlb.get_stats()
accesses = cache_stats.get('accesses', 0)
return {
'cache': cache_stats,
'paging': paging_stats,
'tlb': tlb_stats,
'accesses': accesses
}