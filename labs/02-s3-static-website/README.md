# Lab 2 — Static website hosting on Amazon S3

I used Amazon S3 to host a course demo website. I uploaded the files, reviewed bucket permissions and checked how the browser handled direct object requests and the website endpoint.

The screenshots follow the original coursework order. Dark masks cover identifying details.

## Bucket and uploads

![The new bucket contained zero objects.](evidence/lab2-01.png)

*1. The new bucket contained zero objects.*

![The visible CSV files each showed a successful upload.](evidence/lab2-02.png)

*2. The visible CSV files each showed a successful upload.*

![S3 reported 14 files uploaded, totaling 76.6 KB, with zero failures.](evidence/lab2-03.png)

*3. S3 reported 14 files uploaded, totaling 76.6 KB, with zero failures.*


## Bucket access

![A direct request for the logo returned AccessDenied.](evidence/lab2-04.png)

*4. A direct request for the logo returned `AccessDenied`.*

![The bucket showed Block all public access turned off and no policy in this view.](evidence/lab2-05.png)

*5. The bucket showed Block all public access turned off and no policy in this view.*

![The console confirmed a bucket policy edit.](evidence/lab2-06.png)

*6. The console confirmed a bucket policy edit.*

![Another request for the same logo displayed the image.](evidence/lab2-07.png)

*7. Another request for the same logo displayed the image.*


## Website hosting

![The website loaded, but the page reported a network error when accessing the bucket.](evidence/lab2-08.png)

*8. The website loaded, but the page reported a network error when accessing the bucket.*

![The website endpoint displayed the styled demo page.](evidence/lab2-09.png)

*9. The website endpoint displayed the styled demo page.*

![Opening index.html directly from the object endpoint showed the page without the same styling.](evidence/lab2-10.png)

*10. Opening `index.html` directly from the object endpoint showed the page without the same styling.*

![The direct request for error.html displayed the custom error page.](evidence/lab2-11.png)

*11. The direct request for `error.html` displayed the custom error page.*


## Cross-origin resource sharing (CORS)

![The console confirmed a CORS change.](evidence/lab2-12.png)

*12. The console confirmed a CORS change.*

![The Object Ownership update appeared alongside a policy allowing public object reads and bucket listing.](evidence/lab2-13.png)

*13. The Object Ownership update appeared alongside a policy allowing public object reads and bucket listing.*

![The console confirmed an access control list update.](evidence/lab2-14.png)

*14. The console confirmed an access control list update.*

![A second capture showed a CORS update confirmation.](evidence/lab2-15.png)

*15. A second capture showed a CORS update confirmation.*


The captures confirm that S3 saved the CORS changes. The exact rules and the cause of the network error remain unclear.
