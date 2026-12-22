---
verification: dual-accepted
confidence: high
topic_group: Design infrastructure solutions
topic: Compute
key: c4
retired: Windows Server 2019 node pools left AKS support on 1 March 2026
note: Learn limits virtual nodes to Linux, so the exam bank's key can't serve Windows pods.
---
### exp c1
<b>Different layer: the horizontal pod autoscaler adds pods, and pods still need somewhere to run.</b> It raises or lowers the number of pod replicas (identical copies of your container) as demand moves. Once the nodes are full, the extra replicas sit waiting, so on its own it never touches <i>the time required to provision compute resources</i>.
### exp c2
<b>The source's key marks this, and this bank accepts it too.</b> Virtual nodes send pods to Azure Container Instances (serverless containers with no VM to boot), which is why they look perfect for speed. Microsoft Learn, however, says <q>Virtual nodes are only supported with Linux pods and nodes.</q> The stem asks for <i>Windows Server containers</i>, so they can't run there.
### exp c3
<b>Wrong kind of answer: a Kubernetes version is a prerequisite, and it doesn't scale anything.</b> The version decides which features and node images a cluster may use. You still have to turn on something that adds capacity, so this can't satisfy <i>Support autoscaling for Windows Server containers</i>.
### exp c4
<b>Correct: Microsoft Learn backs this, because it grows the node pool that Windows pods actually run on.</b> The cluster autoscaler watches for pods that can't be placed and adds VM nodes to the pool until they fit, then removes idle ones. Windows containers run on Windows node pools (groups of identical VMs), so this is the option that scales them.
### answer
**The cluster autoscaler.** Windows pods need Windows nodes, and the cluster autoscaler is the option that adds those nodes when pods are stuck waiting. Virtual nodes would start pods faster, but they only take Linux pods, so the Windows requirement removes them.

⚖️ **Two answers accepted.** The exam bank keys virtual nodes, the fastest scale-out AKS offers. Microsoft Learn limits them to Linux, which backs the cluster autoscaler for this stem. The bank's key also scores here in case an exam still uses it.
### walkthrough
Two requirements pull in opposite directions here. <i>Minimize the time required to provision compute resources</i> points at serverless capacity, while <i>Windows Server 2019 nodes</i> decides what that capacity has to be able to run.

The operating system row of the comparison table settles it. A fast option that can't host the workload is out, so check Linux or Windows before you compare speed.

#### What AKS scaling is, in plain English

Azure Kubernetes Service (AKS, Microsoft's managed Kubernetes) runs your containers in **pods**, the smallest unit it schedules. Pods sit on **nodes**, which are ordinary VMs grouped into **node pools** of the same size and operating system. Scaling therefore happens twice: more pods, then more room for them.

Picture a restaurant. Pods are the diners, nodes are the tables. The **horizontal pod autoscaler** lets more diners in, and the **cluster autoscaler** carries in extra tables when people are left standing. **Virtual nodes** are a deal with the café next door: seats are ready at once, but that café only serves Linux guests.

#### How it actually works

Three mechanisms add capacity, and each works at a different level.

##### The horizontal pod autoscaler

It compares live demand, such as CPU use or a queue length, with a target you set, and changes the number of pod replicas to match. It has no control over VMs. If the pool has no free room, the new replicas stay in the **Pending** state.

##### The cluster autoscaler

It looks for exactly those pending pods. When it finds some, it raises the node count of the pool, and Kubernetes places the pods once the new VMs report ready. You switch it on per node pool with a minimum and a maximum count, which also caps your bill.

The price is time. Learn warns that <q>Provisioning VM-based nodes can take several minutes.</q> That's fine for a steady climb and slow for a sudden spike.

##### Virtual nodes and Virtual Kubelet

Virtual nodes present Azure Container Instances (ACI) to the cluster as if it were one very large node. Pods start there without waiting for a VM, and you pay per second while they run. The managed add-on takes Linux pods only.

To push Windows containers into ACI, you install the open-source Virtual Kubelet ACI provider yourself. That's a different option from the built-in virtual nodes, so read the wording closely.

| The question describes | Use | Why |
|---|---|---|
| More copies of an app as traffic rises | Horizontal pod autoscaler | Changes the replica count |
| Pods stuck waiting for room, Windows or Linux | Cluster autoscaler | Adds VM nodes to the pool |
| Sudden bursts of Linux pods, no VM wait | Virtual nodes | Runs the pods in ACI |
| Bursting Windows containers into ACI | Virtual Kubelet ACI provider | Self-installed route for Windows |

#### Decision rule

**If the workload is Windows and the pods have no room, the answer is the cluster autoscaler. If it's Linux and the stem stresses fast scale-out, the answer is virtual nodes. If the stem only talks about the number of pods or replicas, the answer is the horizontal pod autoscaler.**

#### Beginner trap

Matching on speed and stopping there. The fastest option only wins if it can host the workload, and the built-in virtual nodes can't take a Windows pod at any speed.

#### Related details worth banking

- **Pair the two autoscalers.** The usual design runs the horizontal pod autoscaler for pods together with the cluster autoscaler for nodes.
- **Virtual nodes need Azure CNI.** They also can't use persistent volumes or a managed identity attached to the virtual node.
- **Manual scaling goes away.** Once the cluster autoscaler is on, you stop setting the node count by hand.
- **Windows Server 2019 is history on AKS.** Its node pools lost support on 1 March 2026, and Kubernetes 1.33 and later refuse them, so new designs use Windows Server 2022 or later.
### exam
**Spot it.** An AKS scale-out question that names an operating system and asks for one scaling option from a list that mixes pod-level and node-level tools.

**Trigger words.** Windows Server containers · scale-out operations · provision compute resources · autoscaling · virtual nodes · cluster autoscaler

**The trap.** Virtual nodes advertise the fastest scale-out, so anyone who remembers "serverless equals fast" picks them. The words Windows Server appear twice in the stem to test whether you know the Linux-only limit.

**Fast rule.** Read the operating system first. Windows means cluster autoscaler; Linux with bursts means virtual nodes; replicas only means horizontal pod autoscaler. A version number is never a scaling option.

**Under pressure.** Remember one thing: virtual nodes are Linux only. Strike the Kubernetes version first, then the pod autoscaler, and let the operating system choose between the last two. Bank this one in under a minute.
### sources
- [Create and configure an Azure Kubernetes Services (AKS) cluster to use virtual nodes](https://learn.microsoft.com/en-us/azure/aks/virtual-nodes)
- [Azure Kubernetes Service (AKS) scaling overview — HPA, VPA, Cluster Autoscaler, and KEDA](https://learn.microsoft.com/en-us/azure/aks/concepts-scale)
- [Cluster autoscaling in Azure Kubernetes Service (AKS) overview](https://learn.microsoft.com/en-us/azure/aks/cluster-autoscaler-overview)
- [AKS Frequently Asked Questions](https://learn.microsoft.com/en-us/azure/aks/faq)
